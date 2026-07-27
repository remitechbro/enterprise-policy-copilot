from pathlib import Path

from src.evaluation.dataset_loader import (
    load_jsonl_dataset,
    extract_qa_pairs,
)


def get_dataset_file() -> Path:
    """Return the first JSONL evaluation dataset."""

    files = list(Path("data/evaluation").glob("*.jsonl"))

    if not files:
        raise FileNotFoundError(
            "No JSONL dataset found in data/evaluation"
        )

    return files[0]


def test_dataset_loading():
    dataset_file = get_dataset_file()

    records = load_jsonl_dataset(dataset_file)

    assert len(records) > 0


def test_qa_pair_extraction():
    dataset_file = get_dataset_file()

    records = load_jsonl_dataset(dataset_file)
    qa_pairs = extract_qa_pairs(records)

    assert len(qa_pairs) > 0

    first_pair = qa_pairs[0]

    assert "question" in first_pair
    assert "expected_answer" in first_pair

    assert first_pair["question"]
    assert first_pair["expected_answer"]