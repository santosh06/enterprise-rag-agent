import numpy as np

from similarity_calculator import cosine_similarity


vector_a = np.array([
    1,
    2,
    3
])

vector_b = np.array([
    1,
    2,
    3
])

vector_c = np.array([
    0,
    1,
    0
])

vector_d = np.array([
    1,
    0,
    0
])


print("=" * 60)
print("COSINE SIMILARITY TEST")
print("=" * 60)


print(
    "\nSame vectors:"
)

print(
    cosine_similarity(
        vector_a,
        vector_b
    )
)


print(
    "\nPerpendicular vectors:"
)

print(
    cosine_similarity(
        vector_c,
        vector_d
    )
)