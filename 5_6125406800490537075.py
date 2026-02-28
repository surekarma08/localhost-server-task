from flask import Flask, jsonify

app = Flask(__name__)

# Route 1: Plain text response
@app.route("/")
def home():
    return "Hello, TNP Tech Department!"

# Route 2: JSON response
@app.route("/api")
def api():
    return jsonify({
        "message": "Server is running successfully!",
        "status": "success"
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=3000, debug=True)