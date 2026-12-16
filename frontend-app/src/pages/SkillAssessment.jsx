
import { useState } from "react";

function SkillAssessment() {
  const [skills, setSkills] = useState({
    Python: 0,
    Java: 0,
    SQL: 0,
    "Problem Solving": 0,
    "Machine Learning": 0
  });

  const handleChange = (event) => {
    const { name, value } = event.target;

    setSkills({
      ...skills,
      [name]: Number(value)
    });
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    console.log("Student Skills:", skills);
  };

  return (
    <div className="assessment-container">
      <h1>Skill Assessment</h1>

      <p>Rate your current skill level from 0 to 10.</p>

      <form onSubmit={handleSubmit}>
        {Object.keys(skills).map((skill) => (
          <div className="skill-field" key={skill}>
            <label>{skill}</label>

            <input
              type="number"
              name={skill}
              min="0"
              max="10"
              value={skills[skill]}
              onChange={handleChange}
              required
            />
          </div>
        ))}

        <button type="submit">
          Analyze My Career
        </button>
      </form>
    </div>
  );
}

export default SkillAssessment;
