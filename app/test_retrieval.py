from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


print("\nLoading Embedding Model...")

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding Model Loaded")


print("\nLoading FAISS Index...")

db = FAISS.load_local(
    "../vector_store",
    embedding_model,
    allow_dangerous_deserialization=True
)

print("FAISS Index Loaded")


query = input("\nAsk a question: ")


docs = db.similarity_search(
    query,
    k=3
)

print("\n" + "=" * 80)
print("TOP RETRIEVED CHUNKS")
print("=" * 80)

for i, doc in enumerate(docs, start=1):

    print(f"\n\nRESULT {i}")
    print("-" * 50)

    print(doc.page_content[:1000])

    print("\nMetadata:")
    print(doc.metadata)