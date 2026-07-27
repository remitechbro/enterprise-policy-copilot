import os
from pathlib import Path

from azure.core.credentials import AzureKeyCredential
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    HnswAlgorithmConfiguration,
    SearchField,
    SearchFieldDataType,
    SearchIndex,
    SearchableField,
    SimpleField,
    VectorSearch,
    VectorSearchProfile,
)
from dotenv import load_dotenv


load_dotenv(dotenv_path=Path(".env"))


INDEX_NAME = os.getenv(
    "AZURE_SEARCH_INDEX_NAME",
    "policy-index",
)


def get_index_client() -> SearchIndexClient:
    """Create an Azure AI Search index-management client."""

    endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
    api_key = os.getenv("AZURE_SEARCH_API_KEY")

    if not endpoint:
        raise ValueError(
            "AZURE_SEARCH_ENDPOINT is not configured."
        )

    if not api_key:
        raise ValueError(
            "AZURE_SEARCH_API_KEY is not configured."
        )

    return SearchIndexClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(api_key),
    )


def build_policy_index() -> SearchIndex:
    """Define the Enterprise Policy Copilot search index."""

    fields = [
        SimpleField(
            name="chunk_id",
            type=SearchFieldDataType.String,
            key=True,
            filterable=True,
        ),

        SimpleField(
            name="document_id",
            type=SearchFieldDataType.String,
            filterable=True,
        ),

        SearchableField(
            name="document_title",
            type=SearchFieldDataType.String,
            filterable=True,
            sortable=True,
        ),

        SimpleField(
            name="document_version",
            type=SearchFieldDataType.String,
            filterable=True,
        ),

        SearchableField(
            name="owner",
            type=SearchFieldDataType.String,
            filterable=True,
        ),

        SimpleField(
            name="source_file",
            type=SearchFieldDataType.String,
            filterable=True,
        ),

        SimpleField(
            name="section_number",
            type=SearchFieldDataType.String,
            filterable=True,
        ),

        SearchableField(
            name="section_title",
            type=SearchFieldDataType.String,
            filterable=True,
        ),

        SearchableField(
            name="content",
            type=SearchFieldDataType.String,
        ),

        SearchField(
            name="content_vector",
            type=SearchFieldDataType.Collection(
                SearchFieldDataType.Single
            ),
            searchable=True,
            vector_search_dimensions=1536,
            vector_search_profile_name="policy-vector-profile",
        ),
    ]

    vector_search = VectorSearch(
        algorithms=[
            HnswAlgorithmConfiguration(
                name="policy-hnsw"
            )
        ],
        profiles=[
            VectorSearchProfile(
                name="policy-vector-profile",
                algorithm_configuration_name="policy-hnsw",
            )
        ],
    )

    return SearchIndex(
        name=INDEX_NAME,
        fields=fields,
        vector_search=vector_search,
    )


def create_or_update_policy_index() -> SearchIndex:
    """Create or update the policy search index."""

    client = get_index_client()

    index = build_policy_index()

    return client.create_or_update_index(index)