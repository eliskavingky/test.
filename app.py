from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/api/hello", methods=["GET"])
def hello():
    return jsonify({
        "message": "Hello World!",
        "status": "success"
    })


@app.route("/api/data", methods=["POST"])
def data():
    data = request.json
    name = data.get("name")

    return jsonify({
        "message": f"Halo {name}"
    })

if __name__ == "__main__":
    app.run(debug=True)
