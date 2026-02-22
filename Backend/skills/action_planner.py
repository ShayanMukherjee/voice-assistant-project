import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"

def plan_actions(user_input):

    prompt = f"""
You are a device automation AI.

You MUST respond ONLY with valid JSON.

Available actions:
open_app(app)
set_volume(level)
lock_pc()
study_mode()

Examples:

User: open chrome
{{"actions":[{{"type":"open_app","app":"chrome"}}]}}

User: set volume to 30
{{"actions":[{{"type":"set_volume","level":30}}]}}

User: lock my computer
{{"actions":[{{"type":"lock_pc"}}]}}

Now convert this command:

User: {user_input}
"""

    res = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    raw_text = res.json()["response"].strip()
    print(f"🧾 RAW LLM OUTPUT: {raw_text}")

    try:
        start = raw_text.find("{")
        end = raw_text.rfind("}") + 1
        json_text = raw_text[start:end]
        return json.loads(json_text)
    except Exception as e:
        print(f"❌ JSON parse error: {e}")
        return {"actions": []}
