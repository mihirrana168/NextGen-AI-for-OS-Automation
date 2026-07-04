from flask import Flask, request, jsonify
from flask_cors import CORS
from brain.router import handle_command

app = Flask(__name__)
CORS(app)


# ✅ Home Route (Fixes 404)
@app.route("/", methods=["GET"])
def home():
    return "Jarvis Backend Running Successfully"


# ✅ Command Route (Used by Frontend)
@app.route("/command", methods=["POST"])
def command():
    try:
        data = request.get_json()
        text = data.get("text")

        if not text:
            return jsonify({"response": "No command received."})

        response = handle_command(text)

        if response is None:
            response = "Command executed."

        return jsonify({"response": response})

    except Exception as e:
        return jsonify({"response": f"Error: {str(e)}"})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)