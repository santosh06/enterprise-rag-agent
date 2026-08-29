def reciprocal_rank(rank):
    """
    Calculate the reciprocal of a result rank.

    Example:
        rank 1 -> 1.00
        rank 2 -> 0.50
        rank 3 -> 0.33
    """

    if rank is None:
        return 0.0

    return 1.0 / rank


def mean_reciprocal_rank(ranks):
    """
    Calculate Mean Reciprocal Rank (MRR)
    for a list of result ranks.
    """

    if not ranks:
        return 0.0

    reciprocal_ranks = [
        reciprocal_rank(rank)
        for rank in ranks
    ]

    return sum(reciprocal_ranks) / len(reciprocal_ranks)


# ---------------------------------------------------------
# Test individual reciprocal ranks
# ---------------------------------------------------------

test_ranks = [1, 2, 3, None]

print("=" * 70)
print("RECIPROCAL RANK TEST")
print("=" * 70)

for rank in test_ranks:

    rr = reciprocal_rank(rank)

    print(
        f"Rank: {rank} -> "
        f"Reciprocal Rank: {rr:.4f}"
    )


# ---------------------------------------------------------
# Test MRR
# ---------------------------------------------------------

print("\n" + "=" * 70)
print("MEAN RECIPROCAL RANK TEST")
print("=" * 70)


test_cases = [
    [1, 1, 1],
    [1, 2, 3],
    [2, 3, None],
]


for ranks in test_cases:

    mrr = mean_reciprocal_rank(ranks)

    print(
        f"Ranks: {ranks} -> "
        f"MRR: {mrr:.4f}"
    )