import json
import time
from pathlib import Path

from src.generation.embeddings import generate_embedding


INPUT_FILE = Path("data/processed/policy_chunks.jsonl")
OUTPUT_FILE = Path(
    "data/processed/policy_chunks_with_embeddings.jsonl"
)


def load_jsonl(path: Path) -> list[dict]:
    records: list[dict] = []

    if not path.exists():
        return records

    with path.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if line:
                records.append(json.loads(line))

    return records


def append_record(path: Path, record: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("a", encoding="utf-8") as file:
        file.write(
            json.dumps(record, ensure_ascii=False) + "\n"
        )


def generate_embeddings_for_chunks() -> None:
    chunks = load_jsonl(INPUT_FILE)

    if not chunks:
        raise RuntimeError(
            f"No chunks found in {INPUT_FILE}"
        )

    existing = load_jsonl(OUTPUT_FILE)

    completed_ids = {
        record["chunk_id"]
        for record in existing
        if record.get("content_vector")
    }

    print(f"Total chunks: {len(chunks)}")
    print(f"Already completed: {len(completed_ids)}")
    print(
        f"Remaining: {len(chunks) - len(completed_ids)}"
    )
    print()

    completed_this_run = 0

    for index, chunk in enumerate(chunks, start=1):
        chunk_id = chunk["chunk_id"]

        if chunk_id in completed_ids:
            print(
                f"[{index}/{len(chunks)}] "
                f"SKIP {chunk_id}"
            )
            continue

        print(
            f"[{index}/{len(chunks)}] "
            f"{chunk['document_title']} - "
            f"{chunk['section_title']}"
        )

        try:
            embedding = generate_embedding(
                chunk["content"]
            )

            embedded_chunk = {
                **chunk,
                "content_vector": embedding,
            }

            append_record(
                OUTPUT_FILE,
                embedded_chunk,
            )

            completed_ids.add(chunk_id)
            completed_this_run += 1

            print(
                f"  ✓ saved ({len(embedding)} dimensions)"
            )

            # Small delay to avoid unnecessary rapid-fire requests
            time.sleep(0.5)

        except Exception as exc:
            print(
                f"\nEmbedding failed for {chunk_id}."
            )
            print(f"Error: {exc}")
            print(
                "\nProgress has been saved."
            )
            print(
                "Run the same command again to resume."
            )
            raise

    print("\nEmbedding generation complete.")
    print(
        f"Embedded this run: {completed_this_run}"
    )
    print(
        f"Total embedded: {len(completed_ids)}"
    )
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_embeddings_for_chunks()