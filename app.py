from flask import Flask, request
from markupsafe import escape
from pathlib import Path
import ollama


notes = (Path(__file__).parent/"notes.txt").read_text(encoding="utf-8")
rules = f"Answer only from these notes. If the answer is not in the notes, say 'I don't know'.\n{notes}"

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    answer = ""
    if request.method=="POST":
        question = request.form["question"]
        response = ollama.chat(model="llama3.2:3b", messages=[
            {"role": "system", "content": rules},
            {"role": "user", "content": question}
        ])
        answer = response['message']['content']

    return f"""
        <link rel="stylesheet" href="/static/style.css">
        <h1>Tech Corner</h1>
        <form method="post">
          <input name="question" placeholder="Ask a question"> 
          <button>send</button>
        </form>
        <p>You asked: {escape(question)}</p>
        <p>Bot: {escape(answer)}</p>
        """
app.run()