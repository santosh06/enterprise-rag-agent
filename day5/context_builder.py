def build_context(search_results):
    """
    Convert retrieval search results into formatted
    context that can later be provided to an LLM.
    """

    if not search_results:
        return ""

    context_parts = []

    for index, result in enumerate(search_results, start=1):

        source = result["metadata"].get(
            "source",
            "Unknown source"
        )

        content = result["content"]

        context_part = f"""SOURCE {index}: {source}

{content}"""

        context_parts.append(
            context_part
        )

    separator = "\n\n" + ("-" * 60) + "\n\n"

    return separator.join(
        context_parts
    )