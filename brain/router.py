from automation.apps import open_app
from automation.system import shutdown_pc
from automation.web import WebController
from automation.files import create_web_project, create_file, delete_file
from automation.hybrid_ai import ask_ai
from automation.smart_open import smart_open
from automation.system_control import open_app, close_app, open_website, close_everything
from automation.file_control import open_file
from automation.open_control import open_any
from automation.close_control import close_any
from automation.window_switch import switch_to
import psutil
from brain.nlp import detect_intent
import os
from automation.file_search import open_file
from automation.system_control import close_app
import subprocess

from automation.memory import remember, get_memory
from automation.email_handler import (
    authenticate_gmail,
    get_latest_unread_email,
    generate_reply,
    send_email
)

web = WebController()

# ✅ Define global properly
drafted_reply = None


def handle_command(text):
    global drafted_reply

    # ================= BASIC CLEANING =================

    if not text:
        return "I didn't hear anything. Please say that again."

    text = text.lower().strip()

    # Remove wake word
    if text.startswith("jarvis"):
        text = text.replace("jarvis", "", 1).strip()

    if not text:
        return "Please say a command."

    print("Received command:", text)

    # ================= EMAIL =================

    if "check mail" in text:
        authenticate_gmail()

        email_text = get_latest_unread_email()

        if not email_text:
            return "No unread emails found."

        drafted_reply = generate_reply(email_text)

        print("\n📧 Drafted Reply:\n")
        print(drafted_reply)

        return "I drafted a reply. Say 'send it' to confirm."

    if "send it" in text or "confirm" in text:
        if drafted_reply:
            send_email(drafted_reply)
            drafted_reply = None
            return "Email sent successfully."
        else:
            return "No drafted reply available."

    # ================= DEV MODE =================

    if "open vs code" in text and any(x in text for x in ["html", "css", "js"]):
        return create_web_project("my_project")

    # ================= FILE SYSTEM =================

    if text.startswith("make file"):
        filename = text.replace("make file", "").strip()
        return create_file(filename)

    if text.startswith("delete file"):
        filename = text.replace("delete file", "").strip()
        return delete_file(filename)

    # ================= MEDIA =================

    if "auto play" in text:
        song = text.replace("auto play", "").strip()
        web.play_youtube_auto(song)
        return f"Auto playing {song} on YouTube."

    if text.startswith("play"):
        song = text.replace("play", "").strip()
        return web.play_youtube_search(song)

    if "youtube" in text:
        return web.open_youtube("mihir")

    # ================= BROWSER =================

    if "close browser" in text:
        web.close_browser()
        return "Closing automated browser."

    # ================= SYSTEM =================

    if "shutdown" in text:
        shutdown_pc()
        return "Shutting down the system."





    # ================= OPEN =================

    intent = detect_intent(text)

    if text.startswith("open"):

        name = text.replace("open", "").strip()

        if not name:
            return "Please tell me what to open."

        # DIRECT PATH
        if os.path.exists(name):
            os.startfile(name)
            return f"Opening {name}"

        # WEBSITE
        if "." in name:
            open_website(name)
            return f"Opening {name}"

        # APPLICATION
        if open_app(name):
            return f"Opening {name}"

        # FILE SEARCH
        file_result = open_file(name)

        if file_result:
            return file_result

        return f"I couldn't find {name}"

           #CLOSE
    if text.startswith("close"):

        name = text.replace("close", "").strip()

        if not name:
            return "Please tell me what to close."

        if name in ["everything", "all"]:
            for app in ["chrome.exe", "Code.exe", "notepad.exe"]:
                try:
                    subprocess.run(["taskkill", "/F", "/IM", app],
                                   stdout=subprocess.DEVNULL,
                                   stderr=subprocess.DEVNULL)
                except:
                    pass

            return "Closed everything possible"

        return close_app(name)

    # CLOSE EVERYTHING
    if "close everything" in text:
        return close_everything()



    # ================= SWITCH APP =================

    if text.startswith("switch to"):

        name = text.replace("switch to", "", 1).strip()

        if not name:
            return "Please tell me which application to switch to."

        return switch_to(name)

    # ================= MEMORY =================

    if "last command" in text or "what did i say" in text:
        history = get_memory()

        return "Recent commands: " + ", ".join(history)

    # ================= AI FALLBACK =================

    if "show memory" in text:
        history = get_memory()

        return "Recent commands are: " + ", ".join(history)

    try:
        return ask_ai(text)
    except Exception as e:
        print("AI Error:", e)
        return "AI system is currently unavailable."