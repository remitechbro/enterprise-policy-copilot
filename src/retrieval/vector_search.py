import os
from pathlib import Path
from typing import Any

from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery
from dotenv import load_dotenv

from src.generation.embeddings import generate_embedding


load_dotenv(dotenv_path=Path(".env"))


def get_search_client() -> SearchClient:
    """
    Create an Azure AI Search client.
    """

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


def _format_results(
    search_results,
) -> list[dict[str, Any]]:
    """
    Convert Azure AI Search results into
    a consistent Python structure.
    """

    matches: list[dict[str, Any]] = []

    for result in search_results:
        matches.append(
            {
                "score": result["@search.score"],
                "chunk_id": result["chunk_id"],
                "document_id": result["document_id"],
                "document_title": result["document_title"],
                "document_version": result[
                    "document_version"
                ],
                "owner": result["owner"],
                "source_file": result["source_file"],
                "section_number": result[
                    "section_number"
                ],
                "section_title": result["section_title"],
                "content": result["content"],
            }
        )

    return matches


def vector_search(
    query: str,
    top_k: int = 5,
) -> list[dict[str, Any]]:
    """
    Search policy chunks using vector similarity only.
    """

    if not query or not query.strip():
        raise ValueError(
            "Search query cannot be empty."
        )

    query_vector = generate_embedding(
        query.strip()
    )

    vector_query = VectorizedQuery(
        vector=query_vector,
        k_nearest_neighbors=top_k,
        fields="content_vector",
        kind="vector",
    )

    client = get_search_client()

    results = client.search(
        search_text=None,
        vector_queries=[vector_query],
        select=[
            "chunk_id",
            "document_id",
            "document_title",
            "document_version",
            "owner",
            "source_file",
            "section_number",
            "section_title",
            "content",
        ],
        top=top_k,
    )

    return _format_results(results)


def hybrid_search(
    query: str,
    top_k: int = 5,
    vector_k: int = 10,
) -> list[dict[str, Any]]:
    """
    Search using both keyword matching and vector similarity.

    Azure AI Search runs both query types and combines
    their rankings using Reciprocal Rank Fusion.
    """

    if not query or not query.strip():
        raise ValueError(
            "Search query cannot be empty."
        )

    query = query.strip()

    # Create the semantic query vector.
    query_vector = generate_embedding(query)

    vector_query = VectorizedQuery(
        vector=query_vector,
        k_nearest_neighbors=vector_k,
        fields="content_vector",
        kind="vector",
    )

    client = get_search_client()

    results = client.search(
        # Keyword/full-text component
        search_text=query,

        # Vector component
        vector_queries=[vector_query],

        select=[
            "chunk_id",
            "document_id",
            "document_title",
            "document_version",
            "owner",
            "source_file",
            "section_number",
            "section_title",
            "content",
        ],

        top=top_k,
    )

    return _format_results(results)