from flask import Flask, render_template, request, jsonify
from groq import Groq
import os

app = Flask(__name__)

# Initialize Groq client
client = Groq(api_key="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")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"success": False, "reply": "Please enter a message."})

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": user_message}],
            temperature=0.7,
            max_tokens=500
        )
        bot_reply = response.choices[0].message.content
        return jsonify({"success": True, "reply": bot_reply})

    except Exception as error:
        return jsonify({"success": False, "reply": f"Error: {str(error)}"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
