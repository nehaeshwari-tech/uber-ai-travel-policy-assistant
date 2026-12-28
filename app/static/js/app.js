const employeeInput = document.getElementById("employee-id");
const questionInput = document.getElementById("question");
const chatBox = document.getElementById("chat-box");
const sendButton = document.getElementById("send-btn");
const clearButton = document.getElementById("clear-btn");
const errorMessage = document.getElementById("error-message");

const welcomeTemplate = chatBox.innerHTML;

let processing = false;

function addMessage(text, role) {
    const message = document.createElement("div");

    message.classList.add("message", role);
    message.textContent = text;

    chatBox.appendChild(message);
    chatBox.scrollTop = chatBox.scrollHeight;

    return message;
}

async function sendQuestion() {
    const question = questionInput.value.trim();
    const employeeId = employeeInput.value.trim();

    errorMessage.textContent = "";

    if (!question) {
        errorMessage.textContent = "Please enter a question.";
        return;
    }

    if (processing) {
        return;
    }

    const welcomeScreen = document.getElementById("welcome-screen");

    if (welcomeScreen) {
        welcomeScreen.remove();
    }

    addMessage(question, "user");

    questionInput.value = "";
    processing = true;
    sendButton.disabled = true;

    const loadingMessage = addMessage(
        "Checking policy and processing your request...",
        "assistant"
    );

    loadingMessage.classList.add("loading");

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                employee_id: employeeId,
                question: question
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        loadingMessage.remove();

        const assistantMessage = addMessage("", "assistant");
        assistantMessage.innerHTML = data.formatted_answer;

    } catch (error) {
        loadingMessage.remove();
        errorMessage.textContent = error.message;
    } finally {
        processing = false;
        sendButton.disabled = false;
        questionInput.focus();
    }
}

async function clearConversation() {
    if (processing) {
        return;
    }

    errorMessage.textContent = "";

    try {
        const response = await fetch("/clear", {
            method: "POST"
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to clear conversation.");
        }

        chatBox.innerHTML = welcomeTemplate;
        questionInput.value = "";
        chatBox.scrollTop = 0;

    } catch (error) {
        errorMessage.textContent = error.message;
    }
}

sendButton.addEventListener("click", sendQuestion);

clearButton.addEventListener("click", clearConversation);

chatBox.addEventListener("click", function(event) {
    const suggestion = event.target.closest(".suggestion");

    if (!suggestion || processing) {
        return;
    }

    questionInput.value = suggestion.querySelector("span").textContent;
    sendQuestion();
});

questionInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        sendQuestion();
    }
});