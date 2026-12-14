
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

products = [
    "Laptop",
    "Mouse",
    "Keyboard",
    "Phone",
    "Phone Case",
    "Earbuds"
]

purchases = np.array([
    [1, 1, 1, 0, 0, 0],
    [1, 1, 0, 0, 0, 1],
    [0, 0, 0, 1, 1, 1],
    [0, 0, 0, 1, 1, 0],
    [1, 0, 1, 0, 0, 0]
])

similarity = cosine_similarity(purchases.T)

def recommend(product, top_n=2):
    index = products.index(product)

    scores = list(enumerate(similarity[index]))

    scores = sorted(
        scores,
        key=lambda item: item[1],
        reverse=True
    )

    recommendations = [
        products[i]
        for i, score in scores
        if i != index
    ]

    return recommendations[:top_n]

print("Laptop recommendations:", recommend("Laptop"))
print("Phone recommendations:", recommend("Phone"))
