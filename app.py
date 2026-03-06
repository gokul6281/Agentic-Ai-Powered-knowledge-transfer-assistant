from flask import Flask, request, jsonify
from mistral_chat import ask_ai
from fetch_faq import get_faqs

app = Flask(__name__)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    question = data.get("question")
    if not question:
        return jsonify({"error": "Question missing"}), 400

    faqs_text = get_faqs()
    prompt = f"Answer based on these FAQs:\n{faqs_text}\n\nQuestion: {question}"
    answer = ask_ai(prompt)
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
