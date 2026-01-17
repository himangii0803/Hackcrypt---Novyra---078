const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
recognition.lang = "en-US";

function startVoice() {
    recognition.start();
}

recognition.onresult = function(event) {
    document.getElementById("user-input").value = event.results[0][0].transcript;
};
