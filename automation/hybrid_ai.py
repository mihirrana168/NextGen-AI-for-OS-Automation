import requests
import socket
from groq import Groq

# 🔑 ADD YOUR GROQ KEY HERE
GROQ_API_KEY = "YOUR_GROQ_API_KEY"



groq_client = Groq(api_key=GROQ_API_KEY)


def has_internet():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=2)
        return True
    except OSError:
        return False


# ONLINE AI
def ask_online(prompt):
    chat_completion = groq_client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": "You are Jarvis, a futuristic AI assistant. Speak clearly and intelligently."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        model="llama-3.1-8b-instant"
    )

    return chat_completion.choices[0].message.content


# OFFLINE AI (TinyLlama via Ollama)
def ask_offline(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "tinyllama",
            "prompt": f"You are Jarvis AI. Answer clearly.\n\nUser: {prompt}\nJarvis:",
            "stream": False
        }
    )

    return response.json()["response"]


# HYBRID AI
def ask_ai(prompt):
    if has_internet():
        try:
            print("🌐 Using Online AI")
            return ask_online(prompt)
        except Exception as e:
            print("❌ Online AI failed:", e)
            print("Switching to Offline AI")
            return ask_offline(prompt)
    else:
        print("📴 Using Offline AI")
        return ask_offline(prompt)