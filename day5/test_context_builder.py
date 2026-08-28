from context_builder import build_context


search_results = [
    {
        "chunk_id": "chunk_1",

        "content": (
            "Employees receive 20 days of annual "
            "leave every year."
        ),

        "metadata": {
            "source": "leave_policy.txt"
        },

        "similarity_score": 0.82
    },

    {
        "chunk_id": "chunk_2",

        "content": (
            "Employees may work from home up to "
            "two days per week."
        ),

        "metadata": {
            "source": "work_from_home.txt"
        },

        "similarity_score": 0.75
    }
]


print("=" * 60)
print("BUILDING RAG CONTEXT")
print("=" * 60)


context = build_context(
    search_results
)


print("\nCONTEXT:\n")

print(context)


print("\n" + "=" * 60)
print("EMPTY RESULTS TEST")
print("=" * 60)


empty_context = build_context([])

print(f"Empty context: '{empty_context}'")