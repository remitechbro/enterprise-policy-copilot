from src.retrieval.search_index import (
    create_or_update_policy_index,
)


def main() -> None:
    print("Creating Azure AI Search vector index...")

    index = create_or_update_policy_index()

    print("Index created successfully.")
    print(f"Index name: {index.name}")


if __name__ == "__main__":
    main()