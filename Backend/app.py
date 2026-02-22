from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import random
import os
import re

# --- Helper: Extract city from message ---
def extract_city_from_message(message):
    """
    Extract a city name from a user's message using a simple pattern.
    Example: "What's the weather in Delhi?" -> "Delhi"
    """
    match = re.search(r'weather\s+(in|at|for)\s+([A-Za-z\s]+)', message, re.IGNORECASE)
    if match:
        city = match.group(2).strip()
        # Remove trailing words like 'today' or 'now'
        city = re.sub(r'\b(today|now)\b', '', city, flags=re.IGNORECASE).strip()
        return city
    else:
        # Fallback — no city found
        return None


# --- Import custom modules ---
from nlu.predictor import predict_intent
from skills.get_time import get_current_time
from skills.get_weather import get_weather_info
from skills.get_date import get_current_date
from skills.get_day import get_current_day
from skills.web_search import create_search_url
from skills.llm_handler import ask_ollama  # ✅ Ollama integrated
from skills.action_planner import plan_actions
from skills.action_executor import execute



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
    
       # --- ⚡ FORCE AUTOMATION PLANNER FIRST ---
    automation_keywords = ["volume", "open", "lock", "mode"]

    if any(word in user_message.lower() for word in automation_keywords):
        print("⚡ Automation keyword detected → Using AI Action Planner")

        try:
            plan = plan_actions(user_message)

            if plan and plan.get("actions"):
                print(f"⚡ Executing actions: {plan['actions']}")
                result = execute(plan["actions"])
                return {"response": result}
            else:
                # IMPORTANT: stop intent system even if no actions
                print("⚠️ Planner returned no actions.")
                return {"response": "I understood an automation request but couldn't execute it."}

        except Exception as e:
            print(f"❌ Planner error: {e}")
            return {"response": "Automation system error."}


    if intents_list and float(intents_list[0]['probability']) > CONFIDENCE_THRESHOLD:
        tag = intents_list[0]['intent']
        print(f"✅ Matched local intent: '{tag}' with probability: {intents_list[0]['probability']}")

        # --- Skill Executor ---
        if tag == 'get_time':
            return {"response": get_current_time()}

        if tag == 'get_weather':
            # Extract city name from user message
            city = extract_city_from_message(user_message)
            return {"response": get_weather_info(city)}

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
       # --- 🤖 AI Automation Planner (NEW) ---
    print("🧠 No confident local intent. Trying AI Action Planner...")

    try:
        plan = plan_actions(user_message)

        # If planner returned actions → execute automation
        if plan and plan.get("actions"):
            print(f"⚡ Executing actions: {plan['actions']}")
            result = execute(plan["actions"])
            return {"response": result}

    except Exception as e:
        print(f"❌ Planner error: {e}")

    # --- Fallback to normal LLM chat if no actions ---
    print("💬 No automation detected. Falling back to Ollama chat...")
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
