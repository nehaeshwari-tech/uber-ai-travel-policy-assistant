# Data and Document Processing Notes

## Dataset

The project uses fictional corporate travel policies
provided for training purposes.

## Document Ingestion

The ingestion script reads the seven expected text files
and stores their filenames and contents.

Missing, empty and unreadable files are reported.

## Preprocessing

- Normalize line endings.
- Remove unnecessary whitespace.
- Remove unwanted control characters.
- Preserve headings and important policy information.

## Metadata

Each policy contains:

- Source filename
- Policy type
- Country where applicable

## Chunking

Initial chunk size: 500 characters
Initial chunk overlap: 100 characters
Splitting strategy: Recursive character splitting

## Output Files

- cleaned_documents.json
- policy_metadata.json
- policy_chunks.json

## Design Rationale

Focused chunks improve semantic retrieval by reducing
unrelated content. Overlap helps preserve context across
chunk boundaries.

The selected values will be evaluated during Day 2.