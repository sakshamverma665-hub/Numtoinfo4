from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "API is running!",
        "usage": "/get?num=987654321",
        "owner": "@Saksham24_11"
    })

@app.route('/get', methods=['GET'])
def get_data():
    num = request.args.get('num')
    if not num:
        return jsonify({"error": "Please provide ?num=xxxxxxxxxx", "owner": "@Saksham24_11"}), 400

    try:
        # call external API
        url = f"https://xploide.site/Api.php?num={num}"
        res = requests.get(url, timeout=10)
        data = res.json()

        # agar array aata hai
        if isinstance(data, list):
            for item in data:
                item["owner"] = "@Saksham24_11"
        elif isinstance(data, dict):
            data["owner"] = "@Saksham24_11"

        return jsonify(data)

    except Exception as e:
        return jsonify({"error": str(e), "owner": "@Saksham24_11"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)