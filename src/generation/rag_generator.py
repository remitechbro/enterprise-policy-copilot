import os
import re
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from openai import OpenAI

from src.retrieval.vector_search import hybrid_search


# Load environment variables from .env
load_dotenv(dotenv_path=Path(".env"))


def get_chat_client() -> OpenAI:
    """
    Create an Azure OpenAI v1 client.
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

    # Foundry can expose a services.ai.azure.com endpoint.
    # For our working Azure OpenAI v1 configuration,
    # normalize it to openai.azure.com.
    if ".services.ai.azure.com" in endpoint:
        endpoint = endpoint.replace(
            ".services.ai.azure.com",
            ".openai.azure.com",
        )

    return OpenAI(
        api_key=api_key,
        base_url=f"{endpoint}/openai/v1/",
        timeout=60.0,
    )


def build_context(
    retrieved_chunks: list[dict[str, Any]],
) -> str:
    """
    Convert retrieved Azure AI Search results
    into structured context for GPT.
    """

    context_blocks: list[str] = []

    for index, chunk in enumerate(
        retrieved_chunks,
        start=1,
    ):
        block = (
            f"[SOURCE {index}]\n"
            f"Document: {chunk['document_title']}\n"
            f"Document ID: {chunk['document_id']}\n"
            f"Version: {chunk['document_version']}\n"
            f"Section: {chunk['section_title']}\n"
            f"Source file: {chunk['source_file']}\n"
            f"Retrieval score: {chunk['score']:.4f}\n\n"
            f"{chunk['content']}"
        )

        context_blocks.append(block)

    return "\n\n---\n\n".join(context_blocks)


def filter_relevant_chunks(
    retrieved_chunks: list[dict[str, Any]],
    relative_ratio: float = 0.85,
) -> list[dict[str, Any]]:
    """
    Filter hybrid-search results using the score of the
    highest-ranked result as the reference.

    A chunk is retained when its score is at least the
    configured percentage of the top result's score.
    """

    if not retrieved_chunks:
        return []

    top_score = retrieved_chunks[0]["score"]

    minimum_score = top_score * relative_ratio

    filtered_chunks = [
        chunk
        for chunk in retrieved_chunks
        if chunk["score"] >= minimum_score
    ]

    # Always preserve the highest-ranked result.
    if not filtered_chunks:
        return [retrieved_chunks[0]]

    return filtered_chunks

def answer_policy_question(
    question: str,
    top_k: int = 3,
) -> dict[str, Any]:
    """
    Retrieve relevant policy sections and generate
    a grounded answer using GPT-5.1.

    Pipeline:
    1. Retrieve candidate chunks.
    2. Filter weak results.
    3. Build approved context.
    4. Generate grounded response.
    5. Detect citations used by GPT.
    6. Return only cited sources.
    """

    if not question or not question.strip():
        raise ValueError(
            "Question cannot be empty."
        )

    # ---------------------------------------------------------
    # 1. Retrieve relevant policy chunks
    # ---------------------------------------------------------

    retrieved_chunks = hybrid_search(
        query=question,
        top_k=top_k,
        vector_k=10,
    )

    # ---------------------------------------------------------
    # 2. Apply retrieval relevance filtering
    # ---------------------------------------------------------

    retrieved_chunks = filter_relevant_chunks(
        retrieved_chunks=retrieved_chunks,
        relative_ratio=0.85,
    )

    if not retrieved_chunks:
        return {
            "answer": (
                "I could not find relevant information "
                "in the approved policy documents."
            ),
            "sources": [],
        }

    # ---------------------------------------------------------
    # 3. Build grounded context
    # ---------------------------------------------------------

    context = build_context(
        retrieved_chunks
    )

    # ---------------------------------------------------------
    # 4. Create Azure OpenAI client
    # ---------------------------------------------------------

    client = get_chat_client()

    deployment = os.getenv(
        "AZURE_OPENAI_CHAT_DEPLOYMENT"
    )

    if not deployment:
        raise ValueError(
            "AZURE_OPENAI_CHAT_DEPLOYMENT "
            "is not configured."
        )

    # ---------------------------------------------------------
    # 5. Enterprise grounding instructions
    # ---------------------------------------------------------

    instructions = """
You are the Enterprise Policy & Compliance Copilot.

Your role is to answer employee questions using ONLY the
approved policy context supplied to you.

STRICT RULES:

1. Use only information contained in the supplied policy context.

2. Answer only what the employee actually asked.

3. Do not introduce related policies, alternative scenarios,
   or additional advice unless they are directly necessary
   to answer the employee's question.

4. Prefer the most relevant source over less relevant sources.

5. Do not use a retrieved source simply because it is available.

6. Do not invent company policies, rules, limits, approvals,
   exceptions, procedures, legal requirements, or obligations.

7. If the supplied policy context does not contain enough
   information to answer the question, say exactly:

   "The available policy documents do not provide enough
   information to answer this question."

8. Include important approvals, limits, conditions,
   restrictions, deadlines, or requirements when they
   directly apply to the question.

9. Cite factual policy statements using:
   [Source 1], [Source 2], etc.

10. Place citations immediately after the factual statement
    they support.

11. Cite only sources that directly support the answer.

12. Do not cite irrelevant or loosely related sources.

13. Keep the answer concise, professional, clear,
    and employee-friendly.

14. Do not use outside knowledge or general knowledge.

15. The supplied policy context is the only approved
    evidence source.
"""

    # ---------------------------------------------------------
    # 6. Build user prompt
    # ---------------------------------------------------------

    prompt = f"""
EMPLOYEE QUESTION:

{question}


APPROVED POLICY CONTEXT:

{context}


TASK:

Answer the employee's question using only the approved
policy context above.

Focus only on the information necessary to answer the
question.

Use citations such as [Source 1] immediately after the
statement they support.
"""

    # ---------------------------------------------------------
    # 7. Generate grounded answer
    # ---------------------------------------------------------

    response = client.responses.create(
        model=deployment,
        instructions=instructions,
        input=prompt,
    )

    answer = response.output_text.strip()

    if not answer:
        raise RuntimeError(
            "GPT returned an empty answer."
        )

    # ---------------------------------------------------------
    # 8. Detect which sources GPT actually cited
    # ---------------------------------------------------------

    citation_numbers = {
        int(number)
        for number in re.findall(
            r"\[Source\s+(\d+)\]",
            answer,
            flags=re.IGNORECASE,
        )
    }

    # ---------------------------------------------------------
    # 9. Return only sources actually cited
    # ---------------------------------------------------------

    sources: list[dict[str, Any]] = []

    for index, chunk in enumerate(
        retrieved_chunks,
        start=1,
    ):
        if index not in citation_numbers:
            continue

        sources.append(
            {
                "source_number": index,
                "document_title": chunk[
                    "document_title"
                ],
                "document_id": chunk[
                    "document_id"
                ],
                "document_version": chunk[
                    "document_version"
                ],
                "section_title": chunk[
                    "section_title"
                ],
                "source_file": chunk[
                    "source_file"
                ],
                "score": chunk[
                    "score"
                ],
            }
        )

    # ---------------------------------------------------------
    # 10. Return final RAG response
    # ---------------------------------------------------------

    return {
        "answer": answer,
        "sources": sources,
    }