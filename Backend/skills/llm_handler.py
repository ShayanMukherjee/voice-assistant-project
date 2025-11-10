# llm_handler.py — Ollama integration for local LLM responses

from ollama import Client

# Initialize Ollama client (default host: http://localhost:11434)
client = Client()

def ask_ollama(prompt):
    """
    Send a text prompt to the local Ollama model and return the reply.
    """
    try:
        response = client.chat(
            model="llama3",  # Change to the model you have pulled, e.g. "gemma2", "llama3.2", etc.
            messages=[{"role": "user", "content": prompt}],
        )
        # Handle response structure safely
        if "message" in response and "content" in response["message"]:
            return response["message"]["content"]
        elif "response" in response:
            return response["response"]
        else:
            return str(response)
    except Exception as e:
        return f"[Ollama Error] {e}"
