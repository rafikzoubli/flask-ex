from flask import Flask, request, jsonify
from Services import prompt_service as ps

app = Flask(__name__)

@app.route("/getprompt", methods=["POST"])
def get_prompt():
    try:
        user_data = request.get_json(force=True)
    except:
        return jsonify({"error": "Invalid or JSON missing "}), 400

    if not isinstance(user_data, dict):
        return jsonify({"error": "JSON must be a dictionary"}), 400

    result = ps.match_prompt(user_data)

    if "error" in result:
        return jsonify(result), 400

    return jsonify(result)

