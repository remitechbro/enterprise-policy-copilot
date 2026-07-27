import os
import time
from pathlib import Path
from typing import List

from dotenv import load_dotenv
from openai import (
    APIConnectionError,
    APIError,
    OpenAI,
    RateLimitError,
)


load_dotenv(dotenv_path=Path(".env"))


def get_embedding_client() -> OpenAI:
    """
    Create an Azure OpenAI-compatible client using the v1 API.
    """

    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    api_key = os.getenv("AZURE_OPENAI_API_KEY")

    if not endpoint:
        raise ValueError(
            "AZURE_OPENAI_ENDPOINT is not configured."
        )

    if not api_key:
        raise ValueError(
            "AZURE_OPENAI_API_KEY is not configured."
        )

    endpoint = endpoint.rstrip("/")

    # Foundry may display the unified services.ai.azure.com endpoint.
    # Azure OpenAI embeddings use the openai.azure.com v1 endpoint.
    if ".services.ai.azure.com" in endpoint:
        endpoint = endpoint.replace(
            ".services.ai.azure.com",
            ".openai.azure.com",
        )

    base_url = f"{endpoint}/openai/v1/"

    return OpenAI(
        api_key=api_key,
        base_url=base_url,
        timeout=60.0,
    )


def generate_embedding(
    text: str,
    max_retries: int = 5,
) -> List[float]:
    """
    Generate an embedding vector with retry protection.
    """

    if not text or not text.strip():
        raise ValueError(
            "Cannot generate an embedding for empty text."
        )

    deployment_name = os.getenv(
        "AZURE_OPENAI_EMBEDDING_DEPLOYMENT"
    )

    if not deployment_name:
        raise ValueError(
            "AZURE_OPENAI_EMBEDDING_DEPLOYMENT "
            "is not configured."
        )

    client = get_embedding_client()

    for attempt in range(1, max_retries + 1):
        try:
            response = client.embeddings.create(
                model=deployment_name,
                input=text.strip(),
            )

            if not response.data:
                raise RuntimeError(
                    "Azure returned no embedding data."
                )

            return response.data[0].embedding

        except (
            RateLimitError,
            APIConnectionError,
            APIError,
        ) as exc:

            if attempt == max_retries:
                raise RuntimeError(
                    f"Embedding failed after "
                    f"{max_retries} attempts."
                ) from exc

            wait_seconds = 2 ** attempt

            print(
                f"Temporary Azure error. "
                f"Retrying in {wait_seconds}s "
                f"(attempt {attempt}/{max_retries})..."
            )

            time.sleep(wait_seconds)

    raise RuntimeError("Embedding generation failed.")