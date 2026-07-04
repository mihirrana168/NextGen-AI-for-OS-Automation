import socket
import queue
import json
import sounddevice as sd
from vosk import Model, KaldiRecognizer
import speech_recognition as sr


# =============================
# INTERNET CHECK
# =============================
def has_internet():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=2)
        return True
    except OSError:
        return False


# =============================
# OFFLINE VOSK SETUP (LOAD ONCE)
# =============================
model = Model("models/vosk-model-small-en-us-0.15")
recognizer_vosk = KaldiRecognizer(model, 16000)
q = queue.Queue()


def callback(indata, frames, time, status):
    q.put(bytes(indata))


def listen_offline():
    print("📴 Listening (offline)...")

    with sd.RawInputStream(
        samplerate=16000,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=callback
    ):
        while True:
            data = q.get()
            if recognizer_vosk.AcceptWaveform(data):
                result = json.loads(recognizer_vosk.Result())
                text = result.get("text", "")
                return text


# =============================
# ONLINE GOOGLE SPEECH
# =============================
def listen_online():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("🌐 Listening (online)...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)

    return recognizer.recognize_google(audio)


# =============================
# HYBRID LISTEN FUNCTION
# =============================
def listen():

    if has_internet():
        try:
            return listen_online()
        except Exception as e:
            print("⚠ Online speech failed:", e)
            print("Switching to offline...")
            return listen_offline()
    else:
        return listen_offline()