async function parseResume(file) {
    const formData = new FormData();
    formData.append("file", file);
    const response = await fetch("/api/job-screener/parse-cv", {
        method: "POST",
        body: formData
    });
    const data = await response.json();
    return data.text;
}

async function parseJob(url) {
    const response = await fetch(`/api/job-screener/parse-job?url=${encodeURIComponent(url)}`);
    const data = await response.json();
    return data.text;
}

async function analyze() {
    const fileInput = document.getElementById("resume-file");
    const jobUrl = document.getElementById("job-url").value.trim();

    if (!fileInput.files[0] || !jobUrl) {
        alert("Please upload your resume and enter a job URL");
        return;
    }

    const btn = document.getElementById("analyze-btn");
    btn.disabled = true;
    btn.textContent = "Analyzing...";

    try {
        const [resumeText, jobText] = await Promise.all([
            parseResume(fileInput.files[0]),
            parseJob(jobUrl)
        ]);

        document.getElementById("resume-text").value = resumeText;
        document.getElementById("job-text").value = jobText;

        const response = await fetch("/api/job-screener/match", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ resume_text: resumeText, job_text: jobText })
        });

        const data = await response.json();

        document.getElementById("score-value").textContent = data.match_score + "%";
        document.getElementById("score-label").textContent = data.label;
        document.getElementById("result").classList.remove("hidden");

        const circle = document.querySelector(".score-circle");
        if (data.match_score >= 70) {
            circle.style.borderColor = "#22c55e";
        } else if (data.match_score >= 40) {
            circle.style.borderColor = "#f59e0b";
        } else {
            circle.style.borderColor = "#ef4444";
        }

        const adviceResponse = await fetch("/api/job-screener/advise", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ resume_text: resumeText, job_text: jobText })
        });
        const adviceData = await adviceResponse.json();
        document.getElementById("advice-text").textContent = adviceData.advice;
        document.getElementById("advice").classList.remove("hidden");

    } catch (error) {
        alert("Something went wrong. Please try again.");
    } finally {
        btn.disabled = false;
        btn.textContent = "Analyze Match";
    }
}

document.addEventListener("DOMContentLoaded", () => {
    document.getElementById("resume-file").addEventListener("change", (e) => {
        const file = e.target.files[0];
        if (file) {
            document.getElementById("file-label").textContent = file.name;
        }
    });
});