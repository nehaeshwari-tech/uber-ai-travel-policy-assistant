import json
import re
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
POLICY_DIR = BASE_DIR / "data" / "company_policy"
OUTPUT_DIR = BASE_DIR / "data" / "processed"


# Expected policy documents
POLICY_METADATA = {
    "travel_policy_india.txt": {
        "policy_type": "travel",
        "country": "India"
    },
    "travel_policy_us.txt": {
        "policy_type": "travel",
        "country": "US"
    },
    "airport_policy.txt": {
        "policy_type": "airport",
        "country": None
    },
    "employee_eligibility.txt": {
        "policy_type": "eligibility",
        "country": None
    },
    "expense_policy.txt": {
        "policy_type": "expense",
        "country": None
    },
    "cancellation_policy.txt": {
        "policy_type": "cancellation",
        "country": None
    },
    "approval_policy.txt": {
        "policy_type": "approval",
        "country": None
    }
}


def load_documents():
    """Read all expected policy text files."""

    documents = []

    for filename, metadata in POLICY_METADATA.items():

        file_path = POLICY_DIR / filename

        if not file_path.exists():
            print(f"Missing file: {filename}")
            continue

        try:
            content = file_path.read_text(
                encoding="utf-8"
            )

        except (OSError, UnicodeError) as error:
            print(f"Unable to read {filename}: {error}")
            continue

        if not content.strip():
            print(f"Empty document: {filename}")
            continue

        documents.append({
            "source": filename,
            "content": content,
            "metadata": metadata
        })

        print(f"{filename}: {len(content)} characters")

    return documents


def clean_text(text):
    """Normalize whitespace without removing headings."""

    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")
    text = text.replace("\ufeff", "")

    # Remove unwanted control characters
    text = re.sub(
        r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]",
        "",
        text
    )

    # Normalize horizontal whitespace
    text = re.sub(r"[ \t]+", " ", text)

    # Remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def clean_documents(documents):
    """Clean every successfully loaded document."""

    cleaned_documents = []

    for document in documents:

        cleaned_content = clean_text(
            document["content"]
        )

        if not cleaned_content:
            print(
                f"Empty after cleaning: "
                f"{document['source']}"
            )
            continue

        cleaned_documents.append({
            "source": document["source"],
            "content": cleaned_content,
            "metadata": document["metadata"]
        })

    return cleaned_documents


def chunk_documents(documents):
    """Split policy documents into overlapping chunks."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = []

    for document in documents:

        document_chunks = splitter.split_text(
            document["content"]
        )

        for index, chunk in enumerate(
            document_chunks,
            start=1
        ):

            chunks.append({
                "chunk_id": (
                    f"{document['source']}_{index}"
                ),
                "content": chunk,
                "metadata": {
                    "source": document["source"],
                    "policy_type": (
                        document["metadata"]["policy_type"]
                    ),
                    "country": (
                        document["metadata"]["country"]
                    ),
                    "chunk_number": index
                }
            })

    return chunks


def save_json(filename, data):
    """Save processed data as a JSON file."""

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path = OUTPUT_DIR / filename

    with output_path.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"Saved: {output_path}")


def main():

    print("\n--- Loading Documents ---")

    documents = load_documents()

    if not documents:
        print(
            "No valid policy documents were loaded. "
            "Check the data/company_policy folder."
        )
        return

    print("\n--- Cleaning Documents ---")

    cleaned_documents = clean_documents(documents)

    print(
        f"Cleaned documents: "
        f"{len(cleaned_documents)}"
    )

    print("\n--- Chunking Documents ---")

    chunks = chunk_documents(cleaned_documents)

    print(f"Total chunks: {len(chunks)}")

    save_json(
        "cleaned_documents.json",
        cleaned_documents
    )

    save_json(
        "policy_metadata.json",
        [
            {
                "source": document["source"],
                **document["metadata"]
            }
            for document in cleaned_documents
        ]
    )

    save_json(
        "policy_chunks.json",
        chunks
    )

    if len(cleaned_documents) != len(POLICY_METADATA):
        print(
            "\nWarning: Some expected policy files "
            "were missing, empty or unreadable."
        )

    print("\nDocument processing completed.")


if __name__ == "__main__":
    main()