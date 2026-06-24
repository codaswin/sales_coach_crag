from llm import load_llm
from retriever import retrieve_documents

from evaluator import needs_web_search
from web_search import search_web

from prompt import build_prompt

import re


class CRAGEngine:

    def __init__(self):

        print("Loading LLM...")

        self.llm = load_llm()

        print("CRAG Engine Ready")

    def ask(self, query):

        docs, scores = retrieve_documents(query)

        use_web = needs_web_search(scores=scores, docs=docs, query=query)

        if use_web:

            source_type = "WEB"

            print("\nWEB SEARCH TRIGGERED")

            context = search_web(query)

            citations = ["Web Search"]

        else:

            source_type = "PDF"

            print("\nLOCAL KNOWLEDGE USED")

            context = "\n\n--- DOCUMENT ---\n\n".join(doc.page_content for doc in docs)

            citations = []

            for doc in docs:

                page = doc.metadata.get("page_label", "Unknown")

                citations.append(f"Page {page}")

        context = re.sub(r"\s+", " ", context)

        print("\n")
        print("=" * 80)
        print("=" * 80)
        print(context[:2000])
        print("=" * 80)

        prompt = build_prompt(context=context, question=query, source_type=source_type)

        response = self.llm.invoke(prompt)

        return {
            "answer": response.content,
            "source_type": source_type,
            "citations": sorted(list(set(citations))),
        }
