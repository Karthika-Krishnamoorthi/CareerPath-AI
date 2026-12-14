
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

skills = [
    "Python",
    "Java",
    "SQL",
    "Problem Solving",
    "Machine Learning"
]

student_skills = np.array([
    [8, 6, 7, 8, 4]
])

career_profiles = {
    "Python Developer": [9, 5, 6, 8, 5],
    "Data Analyst": [7, 2, 9, 6, 4],
    "Java Developer": [5, 9, 5, 8, 2],
    "Machine Learning Engineer": [8, 3, 6, 8, 10],
    "Backend Developer": [7, 8, 8, 9, 3]
}

career_names = list(career_profiles.keys())

career_matrix = np.array(
    list(career_profiles.values())
)

similarity_scores = cosine_similarity(
    student_skills,
    career_matrix
)[0]

ranked_careers = sorted(
    zip(career_names, similarity_scores),
    key=lambda item: item[1],
    reverse=True
)

print("Career Recommendations")

for career, score in ranked_careers:
    print(career, ":", round(score * 100, 2), "%")
