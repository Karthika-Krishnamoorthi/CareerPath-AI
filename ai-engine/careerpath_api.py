
import sys
import json
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

skills = [
    "Python",
    "Java",
    "SQL",
    "Problem Solving",
    "Machine Learning"
]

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

def analyze_career(student_skills):
    student_vector = np.array([
        [student_skills[skill] for skill in skills]
    ])

    career_names = list(career_profiles.keys())
    career_matrix = np.array(list(career_profiles.values()))

    scores = cosine_similarity(
        student_vector,
        career_matrix
    )[0]

    ranked = sorted(
        zip(career_names, scores),
        key=lambda item: item[1],
        reverse=True
    )

    selected_career = ranked[0][0]
    required_skills = career_profiles[selected_career]

    gaps = {}

    for i, skill in enumerate(skills):
        gap = max(0, required_skills[i] - student_skills[skill])
        if gap > 0:
            gaps[skill] = gap

    roadmap = []

    for skill, gap in sorted(
        gaps.items(),
        key=lambda item: item[1],
        reverse=True
    ):
        roadmap.append({
            "skill": skill,
            "gap": gap,
            "recommendation": learning_resources[skill]
        })

    return {
        "recommendations": [
            {
                "career": career,
                "similarity": round(float(score) * 100, 2)
            }
            for career, score in ranked
        ],
        "selected_career": selected_career,
        "skill_gaps": gaps,
        "learning_roadmap": roadmap
    }

try:
    student_skills = json.load(sys.stdin)

    if set(student_skills.keys()) != set(skills):
        raise ValueError("All five skill values are required")

    for skill, value in student_skills.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 <= value <= 10:
            raise ValueError(f"{skill} must be a number between 0 and 10")

    result = analyze_career(student_skills)
    print(json.dumps(result))

except Exception as error:
    print(json.dumps({"error": str(error)}))
    sys.exit(1)
