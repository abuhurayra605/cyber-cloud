from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

UPLOAD_DIR = "cloud_storage"
os.makedirs(UPLOAD_DIR, exist_ok=True)

ADMIN_USER = "boss@cyber.cloud"
ADMIN_PASS = "secret123"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")
    if username == ADMIN_USER and password == ADMIN_PASS:
        return jsonify({"status": "ACCESS_GRANTED", "token": "cyber-secret-token-999"})
    return jsonify({"detail": "ACCESS_DENIED: Invalid Credentials"}), 401

@app.route("/api/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "No file found"}), 400
    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400
    file.save(os.path.join(UPLOAD_DIR, file.filename))
    return jsonify({"status": "UPLOAD_COMPLETE", "filename": file.filename})

@app.route("/api/files", methods=["GET"])
def list_files():
    files = os.listdir(UPLOAD_DIR)
    return jsonify({"files": files})

@app.route("/api/download/<filename>", methods=["GET"])
def download_file(filename):
    return send_from_directory(UPLOAD_DIR, filename, as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
