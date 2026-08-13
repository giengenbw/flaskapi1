from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "status": "running",
        "message": "Flask API is working"
    })

@app.route("/api/hello", methods=["GET"])
def hello():
    name = request.args.get("name", "World")

    return jsonify({
        "success": True,
        "data": {
            "message": f"Hello, {name}"
        }
    })

@app.route("/api/echo", methods=["POST"])
def echo():
    data = request.json

    return jsonify({
        "success": True,
        "received": data
    })

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )