from src.generation.rag_generator import (
    answer_policy_question,
)


def main() -> None:
    question = (
        "Can I work from another country for a few weeks?"
    )

    print("\nENTERPRISE POLICY COPILOT")
    print("=" * 70)

    print(f"\nQuestion:\n{question}")

    result = answer_policy_question(
        question=question,
        top_k=3,
    )

    print("\nANSWER")
    print("-" * 70)
    print(result["answer"])

    print("\nSOURCES")
    print("-" * 70)

    for source in result["sources"]:
        print(
            f"[Source {source['source_number']}] "
            f"{source['document_title']} | "
            f"{source['section_title']} | "
            f"{source['document_id']} | "
            f"Score: {source['score']:.4f}"
        )


if __name__ == "__main__":
    main()