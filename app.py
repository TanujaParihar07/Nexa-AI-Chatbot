from flask import Flask, render_template, request, jsonify
from chatbot import get_response

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    if not data:
        return jsonify({"reply": "Invalid Request"}), 400

    message = data.get("message", "").strip()

    if message == "":
        return jsonify({"reply": "Please enter a message."})

    response = get_response(message)

    return jsonify({
        "reply": response
    })


if __name__ == "__main__":
    app.run(debug=True)