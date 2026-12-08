import os
from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import load_dotenv
from werkzeug.utils import secure_filename

load_dotenv()

app = Flask(__name__)

# Upload Folder Settings
UPLOAD_FOLDER = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "uploads"
)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = "uploads"

ALLOWED_EXTENSIONS = {"pdf", "docx", "txt", "png", "jpg", "jpeg"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

# Gemini API connection
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

print("Gemini API Key Loaded:", bool(os.getenv("GEMINI_API_KEY")))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/signup")
def signup():
    return render_template("signup.html")

# Display Uploaded Notes
@app.route("/notes")
def show_notes():
      

    notes = os.listdir(UPLOAD_FOLDER)
    return jsonify({"notes": notes})                         

@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"message": "No file selected!"}), 400

    file = request.files["file"]
    subject = request.form.get("subject", "").strip()

    if file.filename == "":
        return jsonify({"message": "Please select a file!"}), 400

    if not allowed_file(file.filename):
        return jsonify({"message": "File type not allowed!"}), 400

    filename = secure_filename(file.filename)
    file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

    return jsonify({
        "message": f"{subject} notes uploaded successfully!"
    })

# AI Learning Buddy
@app.route("/ask-ai", methods=["POST"])
def ask_ai():
    try:
        data = request.get_json(silent=True) or {}
        question = data.get("question", "").strip()

        if not question:
            return jsonify({"answer": "Please enter a question."}), 400

        prompt = f"""
        You are Learning Buddy in Smart Student Resource Hub.
        Explain topics in simple English and Hinglish.
        Help college students with Python, C, HTML, CSS,
        JavaScript, SQL, DBMS and AI/ML.
        Give beginner-friendly and clear answers.

        Student question: {question}
        """

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return jsonify({"answer": response.text})

    except Exception as e:
        print("Gemini Error:", e)
        return jsonify({
            "answer": "Sorry, AI is temporarily unavailable. Please try again."
        }), 500

if __name__ == "__main__":
    app.run(debug=True)