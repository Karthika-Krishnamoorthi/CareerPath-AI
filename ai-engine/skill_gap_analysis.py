
career = "Python Developer"

student_skills = {
    "Python": 5,
    "SQL": 4,
    "Problem Solving": 6,
    "Java": 3,
    "Machine Learning": 2
}

required_skills = {
    "Python": 9,
    "SQL": 7,
    "Problem Solving": 8,
    "Java": 5,
    "Machine Learning": 6
}

print("Career:", career)
print("\nSkill Gap Analysis")

for skill, required_level in required_skills.items():
    current_level = student_skills.get(skill, 0)
    gap = required_level - current_level

    if gap > 0:
        print(skill, "- Improve by", gap, "levels")
    else:
        print(skill, "- Requirement achieved")
