import json
from pathlib import Path
from typing import Any


def load_jsonl_dataset(file_path: str | Path) -> list[dict[str, Any]]:
    """
    Load records from a JSONL dataset.

    Args:
        file_path: Path to the JSONL file.

    Returns:
        A list containing each JSON object from the file.

    Raises:
        FileNotFoundError: If the dataset does not exist.
        ValueError: If a line contains invalid JSON.
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    records: list[dict[str, Any]] = []

    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(
                    f"Invalid JSON on line {line_number} of {path}"
                ) from exc

    return records


def extract_qa_pairs(
    records: list[dict[str, Any]]
) -> list[dict[str, str]]:
    """
    Extract user questions and assistant answers
    from conversation-style records.
    """
    qa_pairs: list[dict[str, str]] = []

    for record in records:
        messages = record.get("messages", [])

        user_message = None
        assistant_message = None

        for message in messages:
            role = message.get("role")
            content = message.get("content")

            if role == "user":
                user_message = content

            elif role == "assistant":
                assistant_message = content

        if user_message and assistant_message:
            qa_pairs.append(
                {
                    "question": user_message,
                    "expected_answer": assistant_message,
                }
            )

    return qa_pairs