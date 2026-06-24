from llm import load_llm
from retriever import load_retriever
from prompt import build_prompt

import re


print("Loading LLM...")
llm = load_llm()

print("Loading Retriever...")
retriever = load_retriever()

print("Sales RAG Ready")


while True:

    query = input("\nAsk: ")

    if query.lower() in ["exit", "quit"]:
        break

    docs = retriever.invoke(query)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    context = re.sub(
        r"\s+",
        " ",
        context
    )

    prompt = build_prompt(
        context=context,
        question=query
    )

    response = llm.invoke(prompt)

    print("\n")
    print("=" * 80)
    print(response.content)
    print("=" * 80)