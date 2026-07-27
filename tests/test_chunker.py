from pathlib import Path

from src.ingestion.document_loader import (
    load_markdown_document,
    load_policy_directory,
)
from src.ingestion.chunker import (
    split_markdown_sections,
    chunk_documents,
)


POLICY_DIR = Path("data/raw/policies")


def test_single_document_chunking():
    document = load_markdown_document(
        POLICY_DIR / "03_annual_leave_policy.md"
    )

    chunks = split_markdown_sections(document)

    assert len(chunks) == 5

    first_chunk = chunks[0]

    assert first_chunk["document_id"] == "HR-AL-003"
    assert first_chunk["section_number"] == "1"
    assert first_chunk["section_title"] == "Annual Leave Entitlement"
    assert first_chunk["chunk_id"] == "HR-AL-003-01"
    assert first_chunk["content"]


def test_all_documents_chunking():
    documents = load_policy_directory(POLICY_DIR)

    chunks = chunk_documents(documents)

    assert len(chunks) > len(documents)

    for chunk in chunks:
        assert chunk["chunk_id"]
        assert chunk["document_title"]
        assert chunk["section_title"]
        assert chunk["source_file"]
        assert chunk["content"]


def test_carry_over_section_exists():
    document = load_markdown_document(
        POLICY_DIR / "03_annual_leave_policy.md"
    )

    chunks = split_markdown_sections(document)

    section_titles = [
        chunk["section_title"]
        for chunk in chunks
    ]

    assert "Carry-Over" in section_titles