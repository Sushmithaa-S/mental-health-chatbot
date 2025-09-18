from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from chatbot import get_response

app = Flask(__name__)
CORS(app)  # Allows frontend to make requests

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_query = data.get("query")

    if not user_query:
        return jsonify({"response": "Please provide a valid input"}), 400

    chatbot_response = get_response(user_query)
    return jsonify({"response": chatbot_response})

if __name__ == "__main__":
    app.run(debug=True)
