from ddgs import DDGS


def search_web(query, max_results=3):

    results_text = []

    with DDGS() as ddgs:

        results = ddgs.text(
            query,
            max_results=max_results
        )

        for result in results:

            title = result.get(
                "title",
                ""
            )

            body = result.get(
                "body",
                ""
            )

            results_text.append(
                f"Title: {title}\nContent: {body}"
            )

    return "\n\n".join(results_text)