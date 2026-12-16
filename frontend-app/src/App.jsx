
import { useState } from "react";
import Home from "./pages/Home";
import SkillAssessment from "./pages/SkillAssessment";
import "./App.css";

function App() {
  const [currentPage, setCurrentPage] = useState("home");

  return (
    <>
      {currentPage === "home" && (
        <Home onGetStarted={() => setCurrentPage("assessment")} />
      )}

      {currentPage === "assessment" && (
        <SkillAssessment />
      )}
    </>
  );
}

export default App;
