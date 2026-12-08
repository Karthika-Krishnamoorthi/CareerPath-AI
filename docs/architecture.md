
# CareerPath AI – System Architecture

## 1. Architecture Overview

CareerPath AI follows a three-layer architecture.

### 1. Frontend – React.js

Responsibilities:
- Display the student dashboard.
- Collect student profile information.
- Display skill assessment forms.
- Show recommended career roles.
- Display skill gaps and learning roadmaps.

### 2. Backend – Node.js and Express.js

Responsibilities:
- Handle frontend API requests.
- Process student information.
- Communicate with the Python AI engine.
- Manage application logic.
- Connect to the database.

### 3. AI Engine – Python

Responsibilities:
- Analyse student skills.
- Compare student skills with career requirements.
- Generate career recommendations.
- Identify skill gaps.
- Generate personalised learning suggestions.

## 2. System Workflow

1. Student enters profile information.
2. Student completes the skill assessment.
3. React frontend sends information to the Node.js backend.
4. Backend sends relevant information to the Python AI engine.
5. Python engine analyses the skills and generates recommendations.
6. Backend returns the results to the frontend.
7. Student views recommended roles, skill gaps and learning roadmap.

## 3. Initial Recommendation Approach

The first version will use an explainable rule-based recommendation approach.

Future versions may integrate machine learning when suitable datasets are available.

## 4. Future Enhancements

- Student authentication.
- Database integration.
- Advanced recommendation algorithms.
- Progress analytics.
- Placement preparation dashboard.
