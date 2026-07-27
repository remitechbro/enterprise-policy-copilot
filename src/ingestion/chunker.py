import re
from typing import Any


def split_markdown_sections(
    document: dict[str, Any]
) -> list[dict[str, Any]]:
    """
    Split a structured Markdown document into section-based chunks.

    Each Markdown level-2 heading beginning with a numbered section
    becomes a separate searchable chunk.

    Args:
        document: Structured document produced by document_loader.

    Returns:
        A list of structured chunks with inherited document metadata.
    """

    content = document["content"]

    section_pattern = re.compile(
        r"(?=^##\s+\d+\.\s+)",
        flags=re.MULTILINE,
    )

    parts = section_pattern.split(content)

    chunks: list[dict[str, Any]] = []
    chunk_number = 1

    for part in parts:
        part = part.strip()

        if not part:
            continue

        # Ignore document header before the first numbered section
        if not re.match(r"^##\s+\d+\.\s+", part):
            continue

        lines = part.splitlines()

        section_heading = lines[0].replace("##", "", 1).strip()

        section_match = re.match(
            r"(?P<number>\d+)\.\s+(?P<title>.+)",
            section_heading,
        )

        if section_match:
            section_number = section_match.group("number")
            section_title = section_match.group("title").strip()
        else:
            section_number = str(chunk_number)
            section_title = section_heading

        chunk_id = (
            f"{document['document_id']}-"
            f"{section_number.zfill(2)}"
        )

        chunks.append(
            {
                "chunk_id": chunk_id,
                "document_id": document["document_id"],
                "document_title": document["document_title"],
                "document_version": document["version"],
                "owner": document["owner"],
                "source_file": document["source_file"],
                "section_number": section_number,
                "section_title": section_title,
                "content": part,
            }
        )

        chunk_number += 1

    return chunks


def chunk_documents(
    documents: list[dict[str, Any]]
) -> list[dict[str, Any]]:
    """
    Convert multiple documents into section-based chunks.
    """

    all_chunks: list[dict[str, Any]] = []

    for document in documents:
        chunks = split_markdown_sections(document)
        all_chunks.extend(chunks)

    return all_chunks