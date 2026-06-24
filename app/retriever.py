from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


def load_vectorstore():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    db = FAISS.load_local(
        "../vector_store",
        embeddings,
        allow_dangerous_deserialization=True
    )

    return db


def retrieve_documents(
    query,
    k=8
):

    db = load_vectorstore()

    results = db.similarity_search_with_score(
        query,
        k=k
    )

    docs = []
    scores = []

    print("\nRetrieved Documents:")
    print("-" * 80)

    for i, (doc, score) in enumerate(
        results,
        start=1
    ):

        docs.append(doc)
        scores.append(score)

        print(f"\nDocument {i}")
        print(f"Score: {score:.4f}")

        print(doc.page_content[:400])

        print("\nMetadata:")
        print(doc.metadata)

    return docs, scores