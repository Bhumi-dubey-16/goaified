import os  # new
from pathlib import Path

import psycopg  # new
from dotenv import load_dotenv  # new
from pgvector.psycopg import register_vector  # new
from sentence_transformers import SentenceTransformer

load_dotenv()  # new
model = SentenceTransformer("all-MiniLM-L6-v2")

with psycopg.connect(os.getenv("DATABASE_URL")) as conn:  # new
    register_vector(conn)  # new
    for path in sorted(Path("policies").glob("*.md")):
        conn.execute("DELETE FROM chunks WHERE doc = %s", (path.stem,))  # new
        text = path.read_text(encoding="utf-8")
        parts = text.split("\n## ")
        for part in parts[1:]:
            section, content = part.split("\n", 1)
            content = content.strip()
            full_text = f"{path.stem}: {section}\n{content}"
            embedding = model.encode(full_text)
            conn.execute(  # new
                "INSERT INTO chunks (doc, section, content, embedding) VALUES (%s, %s, %s, %s)",  # new
                (path.stem, section, content, embedding),  # new
            )  # new

print("Saved!")  # new