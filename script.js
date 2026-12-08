function showMessage() {
    alert("Welcome to Smart Student Resource Hub!");
}

async function askAI() {
    const question = document.getElementById("question").value;
    const answerBox = document.getElementById("ai-answer");

    if (!question.trim()) {
        answerBox.innerText = "Please enter your question!";
        return;
    }

    answerBox.innerText = "AI is thinking...";

    try {
        const response = await fetch("/ask-ai", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question: question })
        });

        const data = await response.json();
        answerBox.innerText = data.answer;

    } catch (error) {
        answerBox.innerText = "Something went wrong. Please try again.";
    }
}

console.log("Learning Buddy JavaScript Loaded!");

// Notes Upload Function
document.getElementById("uploadForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    const form = document.getElementById("uploadForm");
    const message = document.getElementById("upload-message");
    const formData = new FormData(form);

    message.innerText = "Uploading notes...";

    try {
        const response = await fetch("/upload", {
            method: "POST",
            body: formData
        });

        const data = await response.json();
        message.innerText = data.message;

        if (response.ok) {
            form.reset();
        }

    } catch (error) {
        message.innerText = "Upload failed. Please try again.";
        console.error(error);
    }
});
