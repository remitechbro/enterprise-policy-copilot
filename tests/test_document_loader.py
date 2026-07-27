from pathlib import Path

from src.ingestion.document_loader import (
    load_markdown_document,
    load_policy_directory,
)


POLICY_DIR = Path("data/raw/policies")


def test_single_document_loading():
    document_path = POLICY_DIR / "01_employee_handbook.md"

    document = load_markdown_document(document_path)

    assert document["source_file"] == "01_employee_handbook.md"
    assert document["document_title"] == "Employee Handbook"
    assert document["document_id"] == "HR-HB-001"
    assert document["version"] == "2.1"
    assert document["owner"] == "Human Resources"
    assert document["content"]


def test_policy_directory_loading():
    documents = load_policy_directory(POLICY_DIR)

    assert len(documents) == 8

    for document in documents:
        assert document["document_title"]
        assert document["document_id"]
        assert document["content"]