def needs_web_search(
    scores,
    docs,
    query
):

    best_score = min(scores)

    print(
        f"\nBest Retrieval Score: {best_score:.4f}"
    )

    local_context = " ".join(
        doc.page_content
        for doc in docs
    ).lower()

    query_clean = (
        query.lower()
        .replace("what is", "")
        .replace("who is", "")
        .replace("define", "")
        .replace("explain", "")
        .replace("meaning of", "")
        .strip()
    )

    if (
        query_clean
        and query_clean in local_context
    ):

        print(
            f"\nKeyword '{query_clean}' found in local context"
        )

        return False

    return best_score > 1.35