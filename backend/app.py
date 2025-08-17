from flask import Flask, request, jsonify
from chatbot import Chatbot

app = Flask(__name__)
chatbot = Chatbot()

@app.route("/", methods=["GET"])
def index():
    return "Server is running ✅"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    reply = chatbot.get_reply(user_message)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    # Run Flask in debug mode
    app.run(debug=True)
