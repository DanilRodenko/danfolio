async function analyze() {
    const resume = document.getElementById("resume").value.trim();
    const job = document.getElementById("job").value.trim();

    if (!resume || !job) {
        alert("Please fill in both fields");
        return;
    }

    const btn = document.getElementById("analyze-btn");
    btn.disabled = true;
    btn.textContent = "Analyzing...";

    try {
        const response = await fetch("/api/job-screener/match", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ resume_text: resume, job_text: job })
        });

        const data = await response.json();

        document.getElementById("score-value").textContent = data.match_score + "%";
        document.getElementById("score-label").textContent = data.label;

        const result = document.getElementById("result");
        result.classList.remove("hidden");

        const circle = document.querySelector(".score-circle");
        if (data.match_score >= 70) {
            circle.style.borderColor = "#22c55e";
        } else if (data.match_score >= 40) {
            circle.style.borderColor = "#f59e0b";
        } else {
            circle.style.borderColor = "#ef4444";
        }

    } catch (error) {
        alert("Something went wrong. Please try again.");
    } finally {
        btn.disabled = false;
        btn.textContent = "Analyze Match";
    }
}