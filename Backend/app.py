from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import random
import os

# --- Import custom modules ---
from nlu.predictor import predict_intent
from skills.get_time import get_current_time
from skills.get_weather import get_weather_info
from skills.get_date import get_current_date
from skills.get_day import get_current_day
from skills.web_search import create_search_url
from skills.llm_handler import ask_ollama  # ✅ Ollama integrated

# --- Flask setup ---
app = Flask(__name__)
CORS(app)

# --- Load intents file safely ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(BASE_DIR, 'nlu', 'data.json')

with open(data_path, 'r', encoding='utf-8') as f:
    intents = json.load(f)


# --- Core logic for response selection ---
def get_response(intents_list, intents_json, user_message):
    """
    Decides whether to use a local skill or fall back to the LLM.
    """
    # 🔧 Slightly higher threshold = more likely to trigger LLM for free-form queries
    CONFIDENCE_THRESHOLD = 0.90

    if intents_list and float(intents_list[0]['probability']) > CONFIDENCE_THRESHOLD:
        tag = intents_list[0]['intent']
        print(f"✅ Matched local intent: '{tag}' with probability: {intents_list[0]['probability']}")

        # --- Skill Executor ---
        if tag == 'get_time':
            return {"response": get_current_time()}

        if tag == 'get_weather':
            return {"response": get_weather_info()}

        if tag == 'get_date':
            return {"response": get_current_date()}

        if tag == 'get_day':
            return {"response": get_current_day()}

        if tag == 'search_web':
            search_result = create_search_url(user_message)
            return {
                "response": search_result['text'],
                "action": search_result.get('action'),
                "url": search_result.get('url')
            }

        # --- Default text responses (from data.json) ---
        for i in intents_json['intents']:
            if i['tag'] == tag:
                return {"response": random.choice(i['responses'])}

    # --- Fallback to LLM (Ollama) ---
    print(f"🧠 No confident local intent. Passing to Ollama LLM...")
    llm_answer = ask_ollama(user_message)
    return {"response": llm_answer}


# --- API endpoint ---
@app.route('/assistant', methods=['POST'])
def assistant_endpoint():
    data = request.json
    user_message = data.get('command', '').strip()

    if not user_message:
        return jsonify({'error': 'No command provided'}), 400

    predicted_intents = predict_intent(user_message)
    print(f"🎯 Predicted intents: {predicted_intents}")  # Helpful debug output
    response_data = get_response(predicted_intents, intents, user_message)
    return jsonify(response_data)


# --- Run the app ---
if __name__ == '__main__':
    app.run(debug=True, port=5001)
