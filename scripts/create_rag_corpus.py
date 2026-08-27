"""Script to create a serverless Vertex AI RAG corpus and import pg49513.txt.
"""

import sys
import vertexai
from vertexai.preview import rag
from vertexai.preview.rag.utils import resources as rr

PROJECT_ID = "qwiklabs-gcp-03-cf6850c4a932"
LOCATION = "us-central1"  # Serverless RAG Engine is us-central1
GCS_PATH = "gs://travel-concierge-media-cf6850c4a932/rag/pg49513.txt"

PARSING_PROMPT = (
    "Extract the individual useful facts, remedies, plants, herbs, and recipes described in this text. "
    "Ignore and omit all metadata, boilerplate, and Project Gutenberg headers/footers. "
    "Output clean, self-contained prose."
)

def main():
    print(f"Initializing Vertex AI RAG in {PROJECT_ID} ({LOCATION})...")
    vertexai.init(project=PROJECT_ID, location=LOCATION)

    # 1. Switch region's RAG managed DB to serverless mode
    cfg = f"projects/{PROJECT_ID}/locations/{LOCATION}/ragEngineConfig"
    print("Configuring Serverless RAG engine mode...")
    try:
        rag.update_rag_engine_config(
            rag_engine_config=rag.RagEngineConfig(
                name=cfg,
                rag_managed_db_config=rag.RagManagedDbConfig(mode=rr.Serverless()),
            )
        )
    except Exception as e:
        print(f"Notice during update_rag_engine_config: {e}")

    # 2. Create the RAG Corpus
    display_name = "culpeper-herbal-corpus"
    print(f"Creating RAG corpus '{display_name}'...")
    corpus = rag.create_corpus(
        display_name=display_name,
        embedding_model_config=rag.EmbeddingModelConfig(
            publisher_model="publishers/google/models/text-embedding-005"
        ),
    )
    print(f"SUCCESS: Corpus created with name: {corpus.name}")

    # 3. Import and index the document
    print(f"Importing and indexing {GCS_PATH} into corpus...")
    response = rag.import_files(
        corpus_name=corpus.name,
        paths=[GCS_PATH],
        transformation_config=rag.TransformationConfig(
            chunking_config=rag.ChunkingConfig(chunk_size=512, chunk_overlap=100)
        ),
        llm_parser=rag.LlmParserConfig(
            model_name="gemini-2.5-flash",
            custom_parsing_prompt=PARSING_PROMPT,
        ),
    )
    print(f"SUCCESS: Imported {getattr(response, 'imported_rag_files_count', 1)} file(s) into corpus {corpus.name}.")
    
    # Write corpus name to scratch file for reference
    with open("data/corpus_name.txt", "w") as f:
        f.write(corpus.name)

if __name__ == "__main__":
    main()
