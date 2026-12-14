
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

skills = [
    "Python",
    "Java",
    "SQL",
    "Problem Solving",
    "Machine Learning"
]

student_skills = {
    "Python": 5,
    "Java": 3,
    "SQL": 4,
    "Problem Solving": 6,
    "Machine Learning": 2
}

career_profiles = {
    "Python Developer": [9, 5, 6, 8, 5],
    "Data Analyst": [7, 2, 9, 6, 4],
    "Java Developer": [5, 9, 5, 8, 2],
    "Machine Learning Engineer": [8, 3, 6, 8, 10],
    "Backend Developer": [7, 8, 8, 9, 3]
}

learning_resources = {
    "Python": "Python fundamentals and coding practice",
    "Java": "Java OOP and exception handling",
    "SQL": "SQL queries and database practice",
    "Problem Solving": "Arrays, strings and basic DSA",
    "Machine Learning": "NumPy, Pandas and ML fundamentals"
}

student_vector = np.array([
    [student_skills[skill] for skill in skills]
])

career_names = list(career_profiles.keys())
career_matrix = np.array(list(career_profiles.values()))

similarity_scores = cosine_similarity(
    student_vector,
    career_matrix
)[0]

ranked_careers = sorted(
    zip(career_names, similarity_scores),
    key=lambda item: item[1],
    reverse=True
)

print("\n===== CAREERPATH AI =====")

print("\nCAREER RECOMMENDATIONS")

for career, score in ranked_careers:
    print(career, ":", round(score * 100, 2), "%")

selected_career = ranked_careers[0][0]

print("\nSELECTED CAREER:", selected_career)

required_skills = career_profiles[selected_career]

print("\nSKILL GAP ANALYSIS")

skill_gaps = {}

for i, skill in enumerate(skills):
    gap = required_skills[i] - student_skills[skill]

    if gap > 0:
        skill_gaps[skill] = gap
        print(skill, "- Improve by", gap, "levels")
    else:
        print(skill, "- Requirement achieved")

print("\nPERSONALISED LEARNING ROADMAP")

priority_skills = sorted(
    skill_gaps.items(),
    key=lambda item: item[1],
    reverse=True
)

for skill, gap in priority_skills:
    print("\n", skill, "- Gap:", gap)
    print("Recommended:", learning_resources[skill])

print("\n===== ANALYSIS COMPLETED =====")
