function uploadFile() {
    const fileInput = document.getElementById("fileInput");
    const file = fileInput.files[0];
    const loading = document.getElementById("loading");

    if (!file) {
        alert("Please select a file");
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    loading.classList.remove("hidden");
    loading.innerText = "Uploading file...";

    fetch("http://localhost:5000/upload", {
        method: "POST",
        body: formData
    })
    .then(res => res.json())
    .then(data => {
        alert(data.message);
        loading.classList.add("hidden");
    })
    .catch(err => {
        console.error(err);
        alert("File upload failed");
        loading.classList.add("hidden");
    });
}

function askQuestion() {
    const question = document.getElementById("questionInput").value;
    const answerBox = document.getElementById("answerBox");
    const loading = document.getElementById("loading");

    if (!question.trim()) {
        alert("Please enter a question");
        return;
    }

    loading.classList.remove("hidden");
    loading.innerText = "Thinking...";
    answerBox.innerHTML = "";

    fetch("http://localhost:5000/ask", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({question})
    })
    .then(res => res.json())
    .then(data => {
        loading.classList.add("hidden");
        answerBox.innerHTML = `<b>Answer:</b><br>${data.answer}`;
    })
    .catch(err => {
        console.error(err);
        loading.classList.add("hidden");
        answerBox.innerHTML = "Error connecting to AI server";
    });
}
