import { useState } from "react";

function App() {

  const [resume, setResume] = useState(null);
  const [job, setJob] = useState("");
  const [result, setResult] = useState(null);


  const analyzeResume = async () => {

    const formData = new FormData();

    formData.append("resume", resume);
    formData.append("job_description", job);


    const response = await fetch(
      "http://127.0.0.1:5000/analyze",
      {
        method: "POST",
        body: formData
      }
    );


    const data = await response.json();

    setResult(data);
  };


  return (
    <div style={{padding:"40px"}}>

      <h1>AI Resume Analyzer</h1>

      <h3>Upload Resume PDF</h3>

      <input
        type="file"
        accept=".pdf"
        onChange={(e)=>setResume(e.target.files[0])}
      />


      <h3>Paste Job Description</h3>

      <textarea
        rows="8"
        cols="50"
        placeholder="Paste job description here..."
        onChange={(e)=>setJob(e.target.value)}
      />


      <br/><br/>

      <button onClick={analyzeResume}>
        Analyze Resume
      </button>


      {
        result && (
          <div>

            <h2>
              Match Percentage:
              {result.match_percentage}%
            </h2>

            <h3>
              Missing Skills:
            </h3>

            <p>
              {result.missing_skills.join(", ")}
            </p>

            <h3>
              Suggestions:
            </h3>

            <p>
              {result.suggestion}
            </p>

          </div>
        )
      }

    </div>
  )
}

export default App;