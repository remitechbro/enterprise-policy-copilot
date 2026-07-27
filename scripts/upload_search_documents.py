import json
import os
from pathlib import Path

from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from dotenv import load_dotenv


load_dotenv(dotenv_path=Path(".env"))


INPUT_FILE = Path(
    "data/processed/policy_chunks_with_embeddings.jsonl"
)


def load_documents() -> list[dict]:
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {INPUT_FILE}"
        )

    documents: list[dict] = []

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if line:
                documents.append(json.loads(line))

    return documents


def get_search_client() -> SearchClient:
    endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
    api_key = os.getenv("AZURE_SEARCH_API_KEY")
    index_name = os.getenv(
        "AZURE_SEARCH_INDEX_NAME",
        "policy-index",
    )

    if not endpoint:
        raise ValueError(
            "AZURE_SEARCH_ENDPOINT is not configured."
        )

    if not api_key:
        raise ValueError(
            "AZURE_SEARCH_API_KEY is not configured."
        )

    return SearchClient(
        endpoint=endpoint,
        index_name=index_name,
        credential=AzureKeyCredential(api_key),
    )


def upload_documents() -> None:
    documents = load_documents()

    print(f"Loaded documents: {len(documents)}")
    print("Uploading documents to Azure AI Search...")

    client = get_search_client()

    results = client.upload_documents(
        documents=documents
    )

    succeeded = sum(
        1 for result in results if result.succeeded
    )

    failed = len(results) - succeeded

    print(f"Upload succeeded: {succeeded}")
    print(f"Upload failed: {failed}")

    if failed:
        print("\nFailed documents:")

        for result in results:
            if not result.succeeded:
                print(
                    f"- {result.key}: "
                    f"{result.error_message}"
                )

        raise RuntimeError(
            "One or more documents failed to upload."
        )

    print("\nAll documents uploaded successfully.")


if __name__ == "__main__":
    upload_documents()