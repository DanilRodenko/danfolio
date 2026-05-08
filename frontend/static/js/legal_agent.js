let currentMode = "text";
let selectedTool = "auto";

function setMode(mode) {
    currentMode = mode;
    document.querySelectorAll(".tab").forEach(t => t.classList.remove("active"));
    event.target.classList.add("active");
    document.getElementById("text-mode").classList.toggle("hidden", mode !== "text");
    document.getElementById("file-mode").classList.toggle("hidden", mode !== "file");
}

function selectTool(btn) {
    document.querySelectorAll(".tool-btn").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    selectedTool = btn.dataset.tool;
}

async function analyze() {
    const btn = document.getElementById("analyze-btn");

    let inputText = "";
    let filePath = null;

    if (currentMode === "text") {
        inputText = document.getElementById("input-text").value.trim();
        if (!inputText) {
            alert("Please enter contract text or a question");
            return;
        }
    } else {
        const fileInput = document.getElementById("contract-file");
        const question = document.getElementById("question-text").value.trim();
        if (!fileInput.files[0]) {
            alert("Please upload a file");
            return;
        }
        filePath = fileInput.files[0].name;
        inputText = question || "Analyze this contract for risks and red flags";
    }

    btn.disabled = true;
    btn.textContent = "Running agent...";
    document.getElementById("result").classList.add("hidden");

    try {
        const payload = { input_text: inputText };
        if (filePath) payload.file_path = filePath;

        const response = await fetch("/legal/analyze", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            const err = await response.json();
            throw new Error(err.detail || "Server error");
        }

        const data = await response.json();
        renderResult(data);

    } catch (error) {
        alert("Error: " + error.message);
    } finally {
        btn.disabled = false;
        btn.textContent = "Run Agent";
    }
}

function renderResult(data) {
    const toolBadge = document.getElementById("tool-badge");
    const resultTitle = document.getElementById("result-title");
    const resultBody = document.getElementById("result-body");

    toolBadge.textContent = data.tool_used;
    toolBadge.className = "tool-badge " + data.tool_used;

    const titles = {
        analyzer: "Contract Analysis",
        extractor: "Extracted Clause",
        qa: "Answer"
    };
    resultTitle.textContent = titles[data.tool_used] || "Result";

    const r = data.result;
    let html = "";

    if (data.tool_used === "analyzer") {
        html = `
            <div class="result-section">
                <h4>Summary</h4>
                <p>${r.summary || "—"}</p>
            </div>
            <div class="result-section">
                <h4>Risks</h4>
                <ul>${(r.risks || []).map(i => `<li>${i}</li>`).join("")}</ul>
            </div>
            <div class="result-section">
                <h4>Red Flags</h4>
                <ul class="red">${(r.red_flags || []).map(i => `<li>${i}</li>`).join("")}</ul>
            </div>
            <div class="result-section">
                <h4>Recommendation</h4>
                <p class="recommendation">${r.recommendation || "—"}</p>
            </div>
        `;
    } else if (data.tool_used === "extractor") {
        html = `
            <div class="result-section">
                <h4>${r.clause_name || "Clause"}</h4>
                <blockquote>${r.clause_text || "—"}</blockquote>
            </div>
            <div class="result-section">
                <h4>Explanation</h4>
                <p>${r.explanation || "—"}</p>
            </div>
        `;
    } else if (data.tool_used === "qa") {
        html = `
            <div class="result-section">
                <h4>Question</h4>
                <p class="question">${r.question || "—"}</p>
            </div>
            <div class="result-section">
                <h4>Answer</h4>
                <p>${r.answer || "—"}</p>
            </div>
            <div class="result-section">
                <h4>Source</h4>
                <blockquote>${r.source_hint || "—"}</blockquote>
            </div>
        `;
    } else {
        html = `<pre>${JSON.stringify(r, null, 2)}</pre>`;
    }

    resultBody.innerHTML = html;
    document.getElementById("result").classList.remove("hidden");
}

document.addEventListener("DOMContentLoaded", () => {
    document.getElementById("contract-file").addEventListener("change", (e) => {
        const file = e.target.files[0];
        if (file) {
            document.getElementById("file-label").textContent = file.name;
        }
    });
});