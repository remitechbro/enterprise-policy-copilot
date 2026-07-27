from src.retrieval.vector_search import (
    hybrid_search,
)


def main() -> None:
    query = (
        "Can I work from another country "
        "for a few weeks?"
    )

    print("\nHYBRID SEARCH TEST")
    print("=" * 70)

    print(f"\nQuery:\n{query}")

    results = hybrid_search(
        query=query,
        top_k=3,
        vector_k=10,
    )

    for index, result in enumerate(
        results,
        start=1,
    ):
        print(
            f"\nRESULT {index}"
        )
        print("-" * 70)

        print(
            f"Score: {result['score']:.6f}"
        )

        print(
            f"Document: "
            f"{result['document_title']}"
        )

        print(
            f"Section: "
            f"{result['section_title']}"
        )

        print(
            f"Document ID: "
            f"{result['document_id']}"
        )

        print(
            f"Source: "
            f"{result['source_file']}"
        )

        print("\nContent:")
        print(result["content"])


if __name__ == "__main__":
    main()