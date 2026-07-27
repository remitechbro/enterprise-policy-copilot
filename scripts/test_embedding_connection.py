from src.generation.embeddings import generate_embedding


def main() -> None:
    test_text = (
        "Employees may carry over a maximum of five unused "
        "annual leave days."
    )

    print("Testing Azure OpenAI embedding connection...")

    embedding = generate_embedding(test_text)

    print("Connection successful.")
    print(f"Embedding dimensions: {len(embedding)}")
    print(f"First 5 values: {embedding[:5]}")


if __name__ == "__main__":
    main()