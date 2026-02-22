from flask import Flask, request, jsonify
from flask_cors import CORS
import json, os, numpy as np
from dotenv import load_dotenv
from google import genai
from groq import Groq

load_dotenv()
app = Flask(__name__)
CORS(app)

gemini_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

with open("data/embeddings.json") as f:
    chunks = json.load(f)

def embed(text):
    r = gemini_client.models.embed_content(model="models/gemini-embedding-001", contents=text)
    return r.embeddings[0].values

def search(question, k=5):
    qe = embed(question)
    scored = sorted(chunks, key=lambda c: np.dot(qe, c["embedding"]) / (np.linalg.norm(qe) * np.linalg.norm(c["embedding"])), reverse=True)
    return "\n".join([c["text"] for c in scored[:k]])

@app.route("/ask", methods=["POST"])
def ask():
    question = request.json.get("question")
    context = search(question)
    prompt = f"You are an Indian cricket expert. Use this data:\n{context}\n\nAnswer enthusiastically: {question}"
    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return jsonify({"answer": response.choices[0].message.content})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))