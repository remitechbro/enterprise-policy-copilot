from src.retrieval.vector_search import vector_search


def main() -> None:
    query = (
        "Can I work from another country for a few weeks?"
    )

    print(f"\nQuery: {query}")
    print("=" * 70)

    results = vector_search(
        query=query,
        top_k=5,
    )

    for index, result in enumerate(results, start=1):
        print(f"\nRESULT {index}")
        print("-" * 70)

        print(
            f"Score: {result['score']:.4f}"
        )

        print(
            f"Document: {result['document_title']}"
        )

        print(
            f"Section: {result['section_title']}"
        )

        print(
            f"Document ID: {result['document_id']}"
        )

        print(
            f"Source: {result['source_file']}"
        )

        print("\nContent:")
        print(result["content"])


if __name__ == "__main__":
    main()