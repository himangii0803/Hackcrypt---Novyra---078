document.addEventListener("DOMContentLoaded", () => {
    const input = document.getElementById("chat-input");
    const sendBtn = document.getElementById("send-btn");
    const chatBox = document.getElementById("chat-messages");

    // -----------------------------
    // ADD MESSAGE TO UI
    // -----------------------------
    function addMessage(text, sender) {
        const msg = document.createElement("div");
        msg.classList.add("message", sender === "user" ? "user-msg" : "bot-msg");
        msg.innerText = text;
        chatBox.appendChild(msg);
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    // -----------------------------
    // SEND MESSAGE TO BACKEND
    // -----------------------------
    async function sendMessage() {
        const message = input.value.trim();
        if (!message) return;

        // Show user message
        addMessage(message, "user");
        input.value = "";

        // Typing indicator
        const typing = document.createElement("div");
        typing.classList.add("message", "bot-msg");
        typing.innerText = "Typing...";
        chatBox.appendChild(typing);
        chatBox.scrollTop = chatBox.scrollHeight;

        try {
            const res = await fetch("/chat/send", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ message })
            });

            const data = await res.json();

            chatBox.removeChild(typing);
            addMessage(data.reply, "bot");

        } catch (err) {
            chatBox.removeChild(typing);
            addMessage("Something went wrong. Please try again.", "bot");
            console.error(err);
        }
    }

    // -----------------------------
    // EVENTS
    // -----------------------------
    sendBtn.addEventListener("click", sendMessage);

    input.addEventListener("keypress", (e) => {
        if (e.key === "Enter") {
            sendMessage();
        }
    });
});
