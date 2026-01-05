from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from docx import Document
from pathway_app import add_document
from ai_agent import ai_agent  

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "upload"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"message": "No file uploaded"}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"message": "No file selected"}), 400

    filename = file.filename
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    
    try:
        file.save(filepath)
    except Exception as e:
        return jsonify({"message": f"Failed to save file: {str(e)}"}), 500

    text = ""
    if filename.endswith(".txt"):
        with open(filepath, "r", errors="ignore") as f:
            text = f.read()
    elif filename.endswith(".docx"):
        try:
            doc = Document(filepath)
            text = "\n".join([para.text for para in doc.paragraphs])
        except Exception as e:
            return jsonify({"message": f"Failed to read DOCX: {str(e)}"}), 500
    else:
        return jsonify({"message": "Unsupported file type"}), 400

    add_document(text)
    print(f"Received file: {filename}")
    return jsonify({"message": f"File '{filename}' uploaded & indexed successfully"})


@app.route("/ask", methods=["POST"])
def ask():
    question = request.json.get("question", "")
    answer = ai_agent(question)
    return jsonify({"answer": answer})


if __name__ == "__main__":
    app.run(debug=True)
