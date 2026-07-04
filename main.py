from head.ear import listen
from head.mouth import speak
from brain.router import handle_command
import sys

WAKE_WORD = "jarvis"


def main():

    print("🧠 Jarvis Desktop Activated.")
    print("Say 'Jarvis' to activate.")
    print("Say 'exit' to quit.\n")

    while True:

        print("🎧 Listening for wake word...")
        text = listen()

        if not text:
            continue

        text = text.lower().strip()
        print("Heard:", text)

        # Exit condition
        if text in ["exit", "quit", "stop jarvis"]:
            speak("Shutting down. Goodbye.")
            sys.exit()

        # Wake word detection
        if WAKE_WORD in text:

            # Remove wake word
            command = text.replace(WAKE_WORD, "").strip()

            # If user only said "Jarvis"
            if not command:
                speak("Yes?")
                command = listen()
                if not command:
                    continue
                command = command.lower().strip()

            print("Processing:", command)

            try:
                response = handle_command(command)

                if not response:
                    response = "I did not understand that."

            except Exception as e:
                print("Error:", e)
                response = "Something went wrong."

            print("Jarvis:", response)
            speak(response)


if __name__ == "__main__":
    main()