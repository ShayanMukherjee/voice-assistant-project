# voice-assistant-project
AI Voice Assistant Project

An AI-powered voice assistant built using Flask, TensorFlow, and Ollama (LLM integration) — capable of understanding voice commands, performing intelligent tasks like fetching the current time/date/weather, conducting web searches, and holding natural language conversations through deep learning and a large language model fallback.

🚀 Features

✅ Voice Command Recognition – Speak naturally to your assistant via the browser’s Speech Recognition API.
✅ Deep Learning Intent Classification – A TensorFlow-based RNN model predicts user intent with high accuracy.
✅ LLM Integration (Ollama) – When the local model is uncertain, queries are passed to an Ollama-powered LLM for intelligent fallback responses.
✅ Smart Skills – Built-in support for:

🕒 Time queries

📅 Date queries

🌤️ Weather information

🌐 Web search execution
✅ Text-to-Speech Output – The assistant speaks its response back to the user using the browser’s Speech Synthesis API.
✅ Modular Design – Separate Backend and Frontend folders ensure a clean, scalable architecture.

## 🧠 Tech Stack

| Layer | Technologies |
|-------|---------------|
| **Frontend** | HTML, CSS, JavaScript (Web Speech API) |
| **Backend** | Python (Flask, Flask-CORS) |
| **AI / ML** | TensorFlow / Keras (Intent Classification RNN) |
| **LLM Integration** | Ollama (Local Large Language Model API) |
| **Utilities** | NLTK, NumPy, Requests |

---

### 🧩 Project Architecture

```

voice assistant project/
│
├── Backend/
│ ├── app.py # Main Flask backend
│ ├── nlu/ # Natural Language Understanding
│ │ ├── model.py # Deep learning model training script
│ │ ├── predictor.py # Predicts intents from user input
│ │ └── data.json # Intent patterns and responses
│ ├── skills/ # Built-in functional modules
│ │ ├── get_time.py
│ │ ├── get_date.py
│ │ ├── get_day.py
│ │ ├── get_weather.py
│ │ ├── web_search.py
│ │ └── llm_handler.py # Handles Ollama LLM integration
│ └── requirements.txt
│
├── Frontend/
│ ├── index.html
│ ├── script.js # Voice recognition & TTS logic
│ ├── style.css
│ └── assets/ # Images, icons, etc.
│
└── README.md

```


🧪 Model Training (Deep Learning)

The intent classification model was trained using TensorFlow + NLTK.
It uses a bag-of-words approach with lemmatization and a 3-layer feedforward neural network (ReLU activations, dropout regularization, softmax output).

The dataset (data.json) defines multiple intents, each containing:

Patterns → training phrases

Responses → assistant replies

Example:

{
  "intents": [
    {
      "tag": "get_time",
      "patterns": ["What time is it?", "Tell me the time"],
      "responses": ["The current time is {time}"]
    }
  ]
}


When confidence < 0.90, the system intelligently switches to Ollama for natural fallback answers.

⚙️ Installation & Setup
1️⃣ Clone this Repository
git clone https://github.com/ShayanMukherjee/voice-assistant-project.git
cd "voice assistant project"

2️⃣ Create & Activate Virtual Environment
python -m venv venv
venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r Backend/requirements.txt

4️⃣ Start Flask Backend
cd Backend
python app.py


Backend runs at → http://127.0.0.1:5001

5️⃣ Launch Frontend

Simply open Frontend/index.html in your browser.

🧠 How It Works

🎤 You speak a command (e.g. “What’s the weather in Paris?”)

🧩 Speech Recognition converts it to text.

🤖 Intent Model classifies it (e.g. get_weather).

⚙️ If confidence > 0.75 → executes local skill (weather, time, etc.)
If not → query is passed to Ollama for intelligent fallback.

💬 Assistant replies + speaks using browser’s TTS.

🧠 AI Highlights

Deep learning intent detection via TensorFlow/Keras.

Integration of traditional AI (intent model) with modern LLM reasoning (Ollama).

Demonstrates hybrid AI architecture (symbolic + neural).

Expandable to include new intents, APIs, or generative features easily.

🛠️ Future Improvements

🗣️ Continuous listening mode

🌍 Multilingual voice support

🧠 Reinforcement-learning-based response optimization

💬 Chat history and contextual memory

☁️ Cloud deployment with Docker or Render

👨‍💻 Author

Shayan Mukherjee
💼 https://github.com/ShayanMukherjee


🏁 License

This project is released under the MIT License — feel free to use, modify, and share with attribution.
