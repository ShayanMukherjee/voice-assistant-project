// Get references to our HTML elements
const listenBtn = document.getElementById('listenBtn');
const output = document.getElementById('output');
const status = document.getElementById('status');

// API endpoint for our backend
const BACKEND_URL = 'http://127.0.0.1:5001/assistant';

// Check if the browser supports the Web Speech API
const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

if (!SpeechRecognition) {
    status.textContent = "Sorry, your browser doesn't support Speech Recognition.";
} else {
    const recognition = new SpeechRecognition();
    recognition.continuous = false; // Stop listening after one phrase
    recognition.lang = 'en-US';
    recognition.interimResults = false;

    // --- Event Listeners ---
    listenBtn.addEventListener('click', () => {
        status.textContent = "Listening...";
        recognition.start();
    });

    recognition.onresult = async (event) => {
        const command = event.results[0][0].transcript;
        output.textContent = `You said: "${command}"`;
        status.textContent = "Processing...";

        // Send command and get the full response data
        const data = await sendCommandToBackend(command);
        const responseText = data.response;

        // Update the UI with the assistant's response
        output.textContent = responseText;
        speak(responseText); // Make the assistant speak
        status.textContent = "Status: Idle";

        // Check for special actions to perform
        if (data.action === 'open_url' && data.url) {
            console.log("Opening URL:", data.url);
            window.open(data.url, '_blank'); // Opens the URL in a new tab
        }
    };

    recognition.onerror = (event) => {
        status.textContent = `Error listening: ${event.error}`;
    };

    recognition.onend = () => {
        if (status.textContent === "Listening...") {
            status.textContent = "Status: Idle";
        }
    };
}

/**
 * Sends the user's command to the Flask backend.
 * @param {string} command The text command from the user.
 * @returns {Promise<object>} The assistant's full response object.
 */
async function sendCommandToBackend(command) {
    try {
        const response = await fetch(BACKEND_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ command: command }),
        });

        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }

        const data = await response.json();
        return data;

    } catch (error) {
        console.error("Error connecting to the backend:", error);
        return { response: "Sorry, I'm having trouble connecting to my brain right now." };
    }
}

/**
 * Uses the browser's built-in speech synthesis to speak text.
 * @param {string} text The text to be spoken.
 */
function speak(text) {
    // Stop any previous speech
    window.speechSynthesis.cancel();
    
    const utterance = new SpeechSynthesisUtterance(text);
    window.speechSynthesis.speak(utterance);
}