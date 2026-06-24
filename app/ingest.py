from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# ==========================
# 1. LOAD PDF
# ==========================

PDF_PATH = "../data/sales_game.pdf"

print("\nLoading PDF...")

loader = PyPDFLoader(PDF_PATH)
documents = loader.load()

print(f"Loaded {len(documents)} pages")


# ==========================
# 2. SPLIT INTO CHUNKS
# ==========================

print("\nSplitting documents into chunks...")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)

print(f"Chunks Created: {len(chunks)}")


# ==========================
# 3. INSPECT SAMPLE CHUNK
# ==========================

print("\nSample Chunk:\n")
print(chunks[0].page_content[:500])

print("\nMetadata:\n")
print(chunks[0].metadata)


# ==========================
# 4. LOAD EMBEDDING MODEL
# ==========================

print("\nLoading Embedding Model...")

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding Model Loaded")


# ==========================
# 5. TEST EMBEDDING
# ==========================

test_embedding = embedding_model.embed_query(
    "How do I handle sales objections?"
)

print(f"Embedding Dimensions: {len(test_embedding)}")


# ==========================
# 6. CREATE FAISS INDEX
# ==========================

print("\nCreating FAISS Index...")

vectorstore = FAISS.from_documents(
    chunks,
    embedding_model
)

print("FAISS Index Created")


# ==========================
# 7. SAVE FAISS INDEX
# ==========================

print("\nSaving Vector Store...")

vectorstore.save_local("../vector_store")

print("Vector Store Saved Successfully")


# ==========================
# 8. DONE
# ==========================

print("\n==============================")
print("INGESTION COMPLETED")
print("==============================")