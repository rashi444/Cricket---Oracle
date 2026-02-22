import json
import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Load chunks
with open("data/chunks.json", "r") as f:
    chunks = json.load(f)

print(f"Embedding {len(chunks)} chunks...")

embedded = []

for i, chunk in enumerate(chunks):
    try:
        result = client.models.embed_content(
            model="models/gemini-embedding-001",
            contents=chunk["text"]
        )

        embedded.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "embedding": result.embeddings[0].values
        })

        if (i + 1) % 10 == 0:
            print(f"  Done {i+1}/{len(chunks)}...")

        time.sleep(0.3)

    except Exception as e:
        print(f"  ✗ Error on chunk {i}: {e}")

# Save
with open("data/embeddings.json", "w") as f:
    json.dump(embedded, f)

print(f"\n✓ Embedded {len(embedded)} chunks!")
print("Saved to data/embeddings.json ✓")