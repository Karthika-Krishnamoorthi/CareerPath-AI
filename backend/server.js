
const express = require("express");
const cors = require("cors");
const { spawn } = require("child_process");
const path = require("path");

const app = express();
const PORT = 5000;

app.use(cors());
app.use(express.json());

app.get("/", (req, res) => {
    res.json({
        message: "Welcome to CareerPath AI Backend!"
    });
});

app.get("/api/health", (req, res) => {
    res.json({
        status: "success",
        message: "CareerPath AI server is running"
    });
});

app.post("/api/analyze", (req, res) => {
    const pythonFile = path.join(
        __dirname,
        "../ai-engine/careerpath_api.py"
    );

    const python = spawn(
        path.join(__dirname, "../ai-engine/venv/Scripts/python.exe"),
        [pythonFile]
    );

    let output = "";
    let errorOutput = "";

    python.stdout.on("data", (data) => {
        output += data.toString();
    });

    python.stderr.on("data", (data) => {
        errorOutput += data.toString();
    });

    python.on("close", (code) => {
        if (code !== 0) {
            return res.status(500).json({
                error: "Python AI engine failed",
                details: errorOutput
            });
        }

        try {
            res.json(JSON.parse(output));
        } catch (error) {
            res.status(500).json({
                error: "Invalid response from Python AI engine"
            });
        }
    });

    python.stdin.write(JSON.stringify(req.body));
    python.stdin.end();
});

app.listen(PORT, () => {
    console.log(`CareerPath AI server running on port ${PORT}`);
});

