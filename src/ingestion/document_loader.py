from pathlib import Path
from typing import Any


def load_markdown_document(file_path: str | Path) -> dict[str, Any]:
    """
    Load a Markdown policy document and return structured metadata.

    Args:
        file_path: Path to the Markdown file.

    Returns:
        A dictionary containing document metadata and content.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Document not found: {path}")

    if path.suffix.lower() != ".md":
        raise ValueError(f"Unsupported file type: {path.suffix}")

    content = path.read_text(encoding="utf-8").strip()

    if not content:
        raise ValueError(f"Document is empty: {path}")

    lines = content.splitlines()

    title = "Unknown document"
    document_id = ""
    version = ""
    owner = ""

    for line in lines:
        clean_line = line.strip()

        if clean_line.startswith("## ") and title == "Unknown document":
            title = clean_line.replace("## ", "", 1).strip()

        elif clean_line.startswith("**Document ID:**"):
            document_id = clean_line.replace("**Document ID:**", "").strip()

        elif clean_line.startswith("**Version:**"):
            version = clean_line.replace("**Version:**", "").strip()

        elif clean_line.startswith("**Owner:**"):
            owner = clean_line.replace("**Owner:**", "").strip()

    return {
        "source_file": path.name,
        "file_path": str(path),
        "document_title": title,
        "document_id": document_id,
        "version": version,
        "owner": owner,
        "content": content,
    }


def load_policy_directory(directory: str | Path) -> list[dict[str, Any]]:
    """
    Load every Markdown policy document from a directory.
    """

    directory_path = Path(directory)

    if not directory_path.exists():
        raise FileNotFoundError(
            f"Policy directory not found: {directory_path}"
        )

    documents = []

    for file_path in sorted(directory_path.glob("*.md")):
        documents.append(load_markdown_document(file_path))

    return documents