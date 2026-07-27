import json
from pathlib import Path

from src.ingestion.document_loader import load_policy_directory
from src.ingestion.chunker import chunk_documents


POLICY_DIR = Path("data/raw/policies")
OUTPUT_FILE = Path("data/processed/policy_chunks.jsonl")


def export_chunks() -> None:
    """
    Load policy documents, split them into chunks,
    and export the chunks as JSONL.
    """

    documents = load_policy_directory(POLICY_DIR)
    chunks = chunk_documents(documents)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        for chunk in chunks:
            file.write(
                json.dumps(chunk, ensure_ascii=False) + "\n"
            )

    print(f"Loaded documents: {len(documents)}")
    print(f"Created chunks: {len(chunks)}")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    export_chunks()