
skill_gaps = {
    "Python": 4,
    "SQL": 3,
    "Problem Solving": 2,
    "Java": 2,
    "Machine Learning": 4
}

learning_resources = {
    "Python": "Python fundamentals and coding practice",
    "SQL": "SQL queries and database practice",
    "Problem Solving": "Arrays, strings and basic DSA",
    "Java": "Java OOP and exception handling",
    "Machine Learning": "NumPy, Pandas and ML fundamentals"
}

print("PERSONALISED LEARNING ROADMAP")

priority_skills = sorted(
    skill_gaps.items(),
    key=lambda item: item[1],
    reverse=True
)

for skill, gap in priority_skills:
    if gap > 0:
        print("\nSkill:", skill)
        print("Gap:", gap)
        print("Recommended Learning:", learning_resources[skill])
