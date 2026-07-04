import ollama
from brain.context import get_context, update_context
from brain.memory import load_memory

SYSTEM_PROMPT = """
You are Jarvis, an intelligent AI assistant like in Iron Man.
Be confident, concise and helpful.
Always respond in English.
You have memory and context awareness.
"""

def generate_response(user_input):

    # Get conversation history
    history = get_context()

    # Load long-term memory if exists
    user_name = load_memory("user_name")
    memory_injection = ""

    if user_name:
        memory_injection = f"The user's name is {user_name}."

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT + memory_injection}
    ]

    # Add previous context
    messages.extend(history)

    # Add new message
    messages.append({"role": "user", "content": user_input})

    response = ollama.chat(
        model="tinyllama",
        messages=messages
    )

    reply = response["message"]["content"]

    # Update context memory
    update_context("user", user_input)
    update_context("assistant", reply)

    return reply