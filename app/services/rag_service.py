
import json
import logging
import os

import lancedb
from dotenv import load_dotenv
from sqlalchemy import text

from app.database.database import engine
from app.embeddings import get_embeddings
from generation import generate_answer


load_dotenv()

logger = logging.getLogger(__name__)

VECTOR_STORE_PATH = "./.rag_cache/db/lancedb"
TABLE_NAME = "pdf_documents_v2"

EXPECTED_DIMENSIONS = 384


def answer_question(question: str, user_id: int):
    embeddings = get_embeddings()

    query_embedding = embeddings.embed_query(question)

    if len(query_embedding) != EXPECTED_DIMENSIONS:
        raise ValueError(
            f"Expected {EXPECTED_DIMENSIONS}-dimensional embedding, "
            f"received {len(query_embedding)}."
        )

    rows = []

    # PostgreSQL is the primary vector database.
    if engine.dialect.name == "postgresql":

        vector_value = (
            "["
            + ",".join(
                str(float(value)) for value in query_embedding
            )
            + "]"
        )

        with engine.connect() as connection:
            results = connection.execute(
                text("""
                    SELECT *
                    FROM public.match_pdf_chunks(
                        CAST(:query_embedding AS vector),
                        :match_user_id,
                        :match_count
                    )
                """),
                {
                    "query_embedding": vector_value,
                    "match_user_id": user_id,
                    "match_count": 2
                }
            ).mappings().all()

        rows = [
            {
                "text": row["content"],
                "metadata": row["metadata"]
            }
            for row in results
        ]

    else:
        # Local LanceDB fallback.
        if not os.path.exists(VECTOR_STORE_PATH):
            raise FileNotFoundError(
                "LanceDB database not found. Upload a PDF first."
            )

        db = lancedb.connect(VECTOR_STORE_PATH)

        try:
            table = db.open_table(TABLE_NAME)
        except Exception as exc:
            raise FileNotFoundError(
                f"LanceDB table '{TABLE_NAME}' was not found."
            ) from exc

        # Prevent querying an old 3072-dimensional table.
        vector_field = table.schema.field("vector")
        vector_type = vector_field.type

        if getattr(vector_type, "list_size", None) != EXPECTED_DIMENSIONS:
            raise ValueError(
                "The local LanceDB table still uses an old embedding "
                "dimension. PostgreSQL should be used for retrieval."
            )

        results = (
            table.search(query_embedding)
            .where(f"user_id = {int(user_id)}", prefilter=True)
            .limit(2)
            .to_list()
        )

        rows = results

    if not rows:
        return {
            "question": question,
            "answer": "No relevant information found in your uploaded PDFs.",
            "sources": []
        }

    context_parts = []
    sources = []

    for row in rows:
        metadata = row.get("metadata", {})

        if isinstance(metadata, str):
            metadata = json.loads(metadata or "{}")

        if not isinstance(metadata, dict):
            metadata = {}

        pdf_name = metadata.get("pdf_name", "Unknown PDF")

        page_number = metadata.get(
            "page_number",
            metadata.get("page", 0) + 1
        )

        content = row.get("text", row.get("content", ""))

        context_parts.append(
            f"Source: {pdf_name}, Page: {page_number}\n"
            f"Content: {content}"
        )

        source = {
            "pdf_name": pdf_name,
            "page_number": page_number
        }

        if source not in sources:
            sources.append(source)

    context = "\n\n".join(context_parts)

    answer = generate_answer(
        context=context,
        question=question
    )

    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }
