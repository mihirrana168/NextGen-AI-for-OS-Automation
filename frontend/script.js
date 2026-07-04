const orb = document.getElementById("orb");
const micBtn = document.getElementById("micBtn");
const consoleDiv = document.getElementById("console");

let recognition;

if ('webkitSpeechRecognition' in window) {
    recognition = new webkitSpeechRecognition();
    recognition.continuous = false;
    recognition.lang = "en-US";

    recognition.onresult = async function(event) {

    window.speechSynthesis.cancel();

    if (!event.results || !event.results[0] || !event.results[0][0]) {
        console.log("No speech detected.");
        return;
    }

    let text = event.results[0][0].transcript.trim();

    if (text === "") {
        console.log("Empty transcript.");
        return;
    }

    addConsole("You: " + text);

    try {
        let response = await fetch("http://127.0.0.1:5000/command", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text: text })
        });

        let data = await response.json();

        addConsole("Jarvis: " + data.response);
        speak(data.response);

    } catch (err) {
        addConsole("Error connecting to backend.");
        console.error(err);
    }
};
}

micBtn.onclick = function() {
    recognition.start();
};


// -----------------------
// TEXT TO SPEECH
// -----------------------
// ==========================
// FIXED TEXT TO SPEECH
// ==========================
function speak(text) {

    // STOP anything currently speaking
    window.speechSynthesis.cancel();

    // Limit response length (prevents endless talking)
    if (text.length > 600) {
        text = text.substring(0, 600) + "...";
    }

    const utterance = new SpeechSynthesisUtterance(text);

    utterance.rate = 1;
    utterance.pitch = 1;
    utterance.volume = 1;

    utterance.onend = function () {
        console.log("Speech finished.");
    };

    utterance.onerror = function (event) {
        console.error("Speech error:", event);
    };

    window.speechSynthesis.speak(utterance);
}


// -----------------------
// Console Functions
// -----------------------
function addConsole(text) {
    const p = document.createElement("p");
    p.innerText = text;
    consoleDiv.appendChild(p);
    consoleDiv.scrollTop = consoleDiv.scrollHeight;
}

function typeWriter(text) {
    let i = 0;
    const p = document.createElement("p");
    consoleDiv.appendChild(p);

    function typing() {
        if (i < text.length) {
            p.innerText += text.charAt(i);
            i++;
            consoleDiv.scrollTop = consoleDiv.scrollHeight;
            setTimeout(typing, 10);
        }
    }

    typing();
}


// -----------------------
// SOUND REACTIVE ORB
// -----------------------
navigator.mediaDevices.getUserMedia({ audio: true })
.then(stream => {
    const audioContext = new AudioContext();
    const mic = audioContext.createMediaStreamSource(stream);
    const analyser = audioContext.createAnalyser();
    mic.connect(analyser);

    const dataArray = new Uint8Array(analyser.frequencyBinCount);

    function animate() {
        analyser.getByteFrequencyData(dataArray);
        let volume = dataArray.reduce((a, b) => a + b) / dataArray.length;

        let scale = 1 + volume / 180;
        orb.style.transform = `scale(${scale})`;
        orb.style.boxShadow = `0 0 ${volume}px cyan`;

        requestAnimationFrame(animate);
    }

    animate();
});