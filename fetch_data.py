import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("CRICKET_API_KEY")

print("Starting fetch...")

url = "https://api.cricapi.com/v1/matches"
params = {
    "apikey": API_KEY,
    "offset": 0
}

response = requests.get(url, params=params)
data = response.json()

print("Status:", data.get("status"))
print("Total matches found:", len(data.get("data", [])))

# Filter India matches
all_matches = data.get("data", [])

india_matches = [
    match for match in all_matches
    if any("India" in str(team) for team in match.get("teams", []))
]

print(f"India matches in this batch: {len(india_matches)}")

# Show them
for match in india_matches:
    print("→", match.get("name"))
    print("  Status:", match.get("status"))
    print("  Date:", match.get("date"))
    print()

# Save to file
os.makedirs("data", exist_ok=True)
with open("data/india_matches.json", "w") as f:
    json.dump(india_matches, f, indent=2)

print("Done! Saved to data/india_matches.json ✓")