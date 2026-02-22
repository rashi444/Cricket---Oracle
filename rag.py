import json
import os
import time
import numpy as np
from dotenv import load_dotenv
from google import genai
from groq import Groq

load_dotenv()
gemini_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Load embeddings
with open("data/embeddings.json", "r") as f:
    embedded_chunks = json.load(f)

print(f"✓ Loaded {len(embedded_chunks)} chunks into memory!")

def get_query_embedding(question):
    result = gemini_client.models.embed_content(
        model="models/gemini-embedding-001",
        contents=question
    )
    return result.embeddings[0].values

def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def find_relevant_chunks(question, top_k=5):
    question_embedding = get_query_embedding(question)
    
    scored = []
    for chunk in embedded_chunks:
        score = cosine_similarity(question_embedding, chunk["embedding"])
        scored.append((score, chunk["text"]))
    
    scored.sort(reverse=True)
    return [text for score, text in scored[:top_k]]

def ask(question):
    print(f"\n🏏 Question: {question}")
    print("Searching relevant data...")
    
    relevant = find_relevant_chunks(question)
    context = "\n".join(relevant)
    
    prompt = f"""You are an expert on Indian cricket with deep knowledge of match histories, 
player stats, records and legendary moments.

Use the following data to answer the question. If the data doesn't contain enough info, 
use your own cricket knowledge but mention it.

DATA:
{context}

QUESTION: {question}

Give a clear enthusiastic answer like a true cricket fan would!"""

    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    
    print(f"\n🎙️ Answer: {response.choices[0].message.content}")
    print("\n" + "─"*60)

# Test questions
ask("How many Test matches has Virat Kohli played?")
time.sleep(3)
ask("Who won the England U19 vs India U19 final?")
time.sleep(3)
ask("What is MS Dhoni's batting style?")