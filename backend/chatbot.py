class Chatbot:
    def __init__(self):
        # You can load your ML/NLP model here later
        self.default_responses = {
            "hi": "Hello! How are you feeling today?",
            "hello": "Hey! How’s your day going?",
            "bye": "Goodbye! Take care of yourself ❤️",
            "help": "I'm here to listen. Tell me what's on your mind."
        }

    def get_reply(self, message: str) -> str:
        if not message:
            return "I didn’t catch that. Can you repeat?"

        # normalize message
        msg = message.lower().strip()

        # simple rule-based replies
        if msg in self.default_responses:
            return self.default_responses[msg]

        # fallback
        return f"You said: {message}. I’m still learning, but I’m here to listen. 💙"
