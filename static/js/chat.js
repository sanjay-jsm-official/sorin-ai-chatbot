const messageInput = document.getElementById("messageInput");
const messages = document.getElementById("messages");
const welcomeScreen = document.getElementById("welcomeScreen");
const sendBtn = document.getElementById("sendBtn");
const chatHistory = document.getElementById("chatHistory");

let conversationHistory = [];
let currentConversationId = null;
let isSending = false;


// -------------------------
// API Request
// -------------------------

async function apiRequest(url, options = {}) {

    const response = await fetch(url, {
        credentials: "same-origin",
        ...options
    });

    if (response.status === 401) {

        window.location.replace("/login");

        throw new Error("Session expired");
    }

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.detail || "Something went wrong");
    }

    return data;
}


// -------------------------
// Add Message
// -------------------------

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


// -------------------------
// Quick Prompt
// -------------------------

function usePrompt(text) {

    messageInput.value = text;
    messageInput.focus();
}


// -------------------------
// New Chat
// -------------------------

function newChat() {

    if (isSending) {
        return;
    }

    messages.innerHTML = "";
    messageInput.value = "";

    conversationHistory = [];
    currentConversationId = null;

    welcomeScreen.style.display = "block";

    document.querySelectorAll(".history-item").forEach(item => {
        item.classList.remove("active");
    });

    messageInput.focus();
}


function shortenTitle(title, maxLength = 15) {
    if (title.length > maxLength) {
        return title.substring(0, maxLength) + "...";
    }

    return title;
}

// -------------------------
// Load Recent Chats
// -------------------------

async function loadChatHistory() {
    try {
        const conversations = await apiRequest("/conversations");

        chatHistory.innerHTML = "";

        if (conversations.length === 0) {
            chatHistory.textContent = "No recent chats";
            return;
        }

        conversations.forEach(chat => {
            const item = document.createElement("div");
            item.className = "history-item";
            item.dataset.id = chat.id;

            if (chat.id === currentConversationId) {
                item.classList.add("active");
            }

            const title = document.createElement("span");
            title.className = "chat-title";
            title.textContent = shortenTitle(chat.title || "New Chat", 15);
            title.title = chat.title || "New Chat";

            // DELETE BUTTON
            const deleteBtn = document.createElement("button");
            deleteBtn.type = "button";
            deleteBtn.className = "delete-chat-btn";
            deleteBtn.textContent = "🗑";
            deleteBtn.title = "Delete conversation";

            deleteBtn.onclick = function(event) {
                event.stopPropagation();
                deleteConversation(chat.id);
            };

            item.onclick = function() {
                openConversation(chat.id);
            };

            item.appendChild(title);
            item.appendChild(deleteBtn);
            chatHistory.appendChild(item);
        });

    } catch (error) {
        console.error("History error:", error);
        chatHistory.textContent = "Unable to load history";
    }
}


// -------------------------
// Open Previous Chat
// -------------------------

async function openConversation(id) {

    if (isSending) {
        return;
    }

    try {

        const chat = await apiRequest("/conversations/" + id);

        messages.innerHTML = "";

        conversationHistory = [];

        currentConversationId = chat.id;

        welcomeScreen.style.display = "none";

        chat.messages.forEach(msg => {

            const type = msg.role === "user" ? "user" : "ai";

            addMessage(msg.content, type);

            conversationHistory.push({
                role: msg.role,
                parts: [
                    { text: msg.content }
                ]
            });

        });

        document.querySelectorAll(".history-item").forEach(item => {

            item.classList.toggle(
                "active",
                Number(item.dataset.id) === currentConversationId
            );

        });

    } catch (error) {

        console.error("Open chat error:", error);
    }
}


// -------------------------
// Send Message
// -------------------------

async function sendMessage() {

    const message = messageInput.value.trim();

    if (!message || isSending) {
        return;
    }

    isSending = true;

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

        const data = await apiRequest("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                messages: conversationHistory,
                conversation_id: currentConversationId
            })

        });

        typing.remove();

        const reply = data.reply;

        currentConversationId = data.conversation_id;

        addMessage(reply, "ai");

        conversationHistory.push({
            role: "model",
            parts: [
                { text: reply }
            ]
        });

        await loadChatHistory();

    } catch (error) {

        typing.remove();

        conversationHistory.pop();

        addMessage(
            "Error: " + error.message,
            "ai"
        );

    } finally {

        isSending = false;

        sendBtn.disabled = false;
        sendBtn.textContent = "Send ↑";

        messageInput.focus();
    }
}


// -------------------------
// Enter Key
// -------------------------

messageInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter" && !event.shiftKey) {

        event.preventDefault();

        sendMessage();
    }

});


// -------------------------
// Initialize Page
// -------------------------

document.addEventListener("DOMContentLoaded", function() {

    loadChatHistory();

});


// -------------------------
// Logout
// -------------------------

async function logoutUser() {
    try {
        const response = await fetch("/logout", {
            method: "POST",
            credentials: "same-origin"
        });

        if (!response.ok) {
            throw new Error("Logout failed");
        }

        window.location.replace("/login");
    } catch (error) {
        console.error("Logout error:", error);
        alert("Could not log out. Please try again.");
    }
}

async function deleteConversation(id) {
    if (isSending) return;

    if (!confirm("Delete this conversation?")) return;

    try {
        await apiRequest("/conversations/" + id, {
            method: "DELETE"
        });

        if (Number(currentConversationId) === Number(id)) {
            newChat();
        }

        await loadChatHistory();

    } catch (error) {
        console.error("Delete error:", error);
        alert("Unable to delete conversation.");
    }
}
