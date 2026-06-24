from crag_engine import CRAGEngine


engine = CRAGEngine()


while True:

    query = input("\nAsk: ")

    if query.lower() in [
        "exit",
        "quit"
    ]:
        break

    result = engine.ask(
        query
    )

    print("\n")
    print("=" * 80)

    print(
        f"SOURCE: {result['source_type']}"
    )

    print("=" * 80)

    print(
        result["answer"]
    )

    print("\nSources:")

    for source in result[
        "citations"
    ]:

        print(
            f"- {source}"
        )

    print("=" * 80)