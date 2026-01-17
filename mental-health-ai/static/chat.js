function sendMessage() {
    const input = document.getElementById("message");
    const msg = input.value.trim();
    if (!msg) return;

    addMessage("You", msg);
    input.value = "";

    fetch("/chat/send", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message: msg})
    })
    .then(res => res.json())
    .then(data => {
        addMessage("Bot", data.reply);
        speakText(data.reply);
    });
}

function addMessage(sender, text) {
    const box = document.getElementById("chat-box");
    const msgDiv = document.createElement("div");
    msgDiv.className = sender === "You" ? "msg user" : "msg bot";
    msgDiv.innerHTML = `<b>${sender}:</b> ${text}`;
    box.appendChild(msgDiv);
    box.scrollTop = box.scrollHeight;
}

function startVoice() {
    const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
    recognition.lang = "en-US";

    recognition.onresult = function(event) {
        document.getElementById("message").value = event.results[0][0].transcript;
        sendMessage();
    };

    recognition.start();
}

function speakText(text) {
    const speech = new SpeechSynthesisUtterance(text);
    speech.lang = "en-US";
    window.speechSynthesis.speak(speech);
}
