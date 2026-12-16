
function Home({ onGetStarted }) {
  return (
    <div className="home-container">
      <nav className="navbar">
        <h2>CareerPath AI</h2>
        <span>Smart Career Guidance</span>
      </nav>

      <main className="hero-section">
        <h1>Discover Your Career Path</h1>

        <p>
          Analyze your skills, explore suitable career options,
          and build a personalized learning roadmap with AI.
        </p>

        <button onClick={onGetStarted}>
          Get Started
        </button>
      </main>
    </div>
  );
}

export default Home;
