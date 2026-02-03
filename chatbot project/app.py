from flask import Flask, render_template, request, jsonify
from chatbot.faq import find_answer
from chatbot.memory import save_chat, get_history
from chatbot.tickets import raise_ticket
from chatbot.suggestions import get_suggestions

app = Flask(__name__)
USER_ID = "demo_user"

@app.route("/")
def home():
    return render_template("index.html")

# default questions on page load
@app.route("/default-questions")
def default_questions():
    return jsonify([
        "How to reset password?",
        "I have a login issue",
        "Contact customer support",
        "What can this assistant do?",
        "I want to raise a ticket"
    ])

@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json["message"].lower().strip()

    if msg in ["hi", "hello", "hey"]:
        reply = "Hello 👋 I am your AI support assistant. How can I help you today?"

    else:
        reply = find_answer(msg)

        if not reply:
            raise_ticket(USER_ID, msg)
            reply = "I'm not fully sure about this. I've raised a support ticket for you."

    save_chat(USER_ID, msg, reply)

    return jsonify({
        "reply": reply,
        "suggestions": get_suggestions(msg)

        
    })

@app.route("/history")
def history():
    return jsonify(get_history(USER_ID))

if __name__ == "__main__":
    app.run(debug=True)
