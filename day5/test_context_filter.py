from context_filter import (
    filter_context_results
)


search_results = [
    {
        "chunk_id": "chunk_1",
        "content": "Employees receive 20 days of annual leave.",
        "metadata": {
            "source": "leave_policy.txt"
        },
        "similarity_score": 0.82
    },
    {
        "chunk_id": "chunk_2",
        "content": "Employees may work from home.",
        "metadata": {
            "source": "work_from_home.txt"
        },
        "similarity_score": 0.50
    },
    {
        "chunk_id": "chunk_3",
        "content": "Employees must obtain travel approval.",
        "metadata": {
            "source": "travel_policy.txt"
        },
        "similarity_score": 0.31
    }
]


print("=" * 60)
print("ORIGINAL SEARCH RESULTS")
print("=" * 60)

for result in search_results:

    print(
        f"{result['chunk_id']} "
        f"→ {result['similarity_score']}"
    )


print("\n" + "=" * 60)
print("FILTERED RESULTS")
print("=" * 60)


filtered_results = filter_context_results(
    search_results,
    min_similarity=0.55
)


for result in filtered_results:

    print(
        f"{result['chunk_id']} "
        f"→ {result['similarity_score']}"
    )


print("\n" + "=" * 60)
print("RESULT COUNT")
print("=" * 60)

print(
    f"Original: {len(search_results)}"
)

print(
    f"Filtered: {len(filtered_results)}"
)