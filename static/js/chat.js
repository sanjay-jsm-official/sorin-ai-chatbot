const messageInput = document.getElementById("messageInput");
const messages = document.getElementById("messages");
const welcomeScreen = document.getElementById("welcomeScreen");
const sendBtn = document.getElementById("sendBtn");

let conversationHistory = [];


function addMessage(text, type) {

    const message = document.createElement("div");

    message.classList.add("message");

    if (type === "user") {
        message.classList.add("user-message");
    } else {
        message.classList.add("ai-message");
    }

    message.textContent = text;

    messages.appendChild(message);

    messages.scrollTop = messages.scrollHeight;
}


function usePrompt(text) {

    messageInput.value = text;
    messageInput.focus();
}


function newChat() {

    messages.innerHTML = "";
    messageInput.value = "";
    conversationHistory = [];

    welcomeScreen.style.display = "block";
}


async function sendMessage() {

    const message = messageInput.value.trim();

    if (!message || sendBtn.disabled) {
        return;
    }

    welcomeScreen.style.display = "none";

    addMessage(message, "user");

    conversationHistory.push({
        role: "user",
        parts: [
            { text: message }
        ]
    });

    messageInput.value = "";

    sendBtn.disabled = true;
    sendBtn.textContent = "Thinking...";

    const typing = document.createElement("div");

    typing.className = "message ai-message";
    typing.textContent = "🤖 Sorin is thinking...";

    messages.appendChild(typing);

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                messages: conversationHistory
            })

        });

        const data = await response.json();

        typing.remove();

        if (!response.ok) {
            throw new Error(data.detail || "Something went wrong");
        }

        const reply = data.reply;

        addMessage(reply, "ai");

        conversationHistory.push({
            role: "model",
            parts: [
                { text: reply }
            ]
        });

    } catch (error) {

        typing.remove();

        addMessage(
            "Error: " + error.message,
            "ai"
        );

    } finally {

        sendBtn.disabled = false;
        sendBtn.textContent = "Send ↑";

        messageInput.focus();
    }
}


messageInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter" && !event.shiftKey) {

        event.preventDefault();

        sendMessage();
    }

});
