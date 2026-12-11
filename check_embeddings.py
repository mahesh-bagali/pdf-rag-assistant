
from sqlalchemy import text
from app.database.database import engine

with engine.connect() as connection:
    columns = connection.execute(
        text("""
            SELECT column_name, is_nullable
            FROM information_schema.columns
            WHERE table_schema = 'public'
              AND table_name = 'pdf_chunks'
              AND column_name LIKE 'embedding%'
            ORDER BY column_name
        """)
    ).all()

    counts = connection.execute(
        text("""
            SELECT
                COUNT(*) AS total,
                COUNT(embedding) AS old_count,
                COUNT(embedding_new) AS new_count
            FROM public.pdf_chunks
        """)
    ).one()

    print("Embedding columns:", columns)
    print("Chunk counts:", counts)
