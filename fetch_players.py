import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("CRICKET_API_KEY")

os.makedirs("data", exist_ok=True)

def search_player(name):
    url = "https://api.cricapi.com/v1/players"
    params = {
        "apikey": API_KEY,
        "search": name
    }
    response = requests.get(url, params=params)
    data = response.json()
    
    if data.get("status") == "success":
        results = data.get("data", [])
        if results:
            # Return the first match
            player = results[0]
            print(f"  ✓ Found: {player.get('name')} | ID: {player.get('id')}")
            return player
        else:
            print(f"  ✗ No results for {name}")
            return None
    else:
        print(f"  ✗ Error:", data.get("reason"))
        return None

def get_player_info(player_id, name):
    url = "https://api.cricapi.com/v1/players_info"
    params = {
        "apikey": API_KEY,
        "id": player_id
    }
    response = requests.get(url, params=params)
    data = response.json()
    
    if data.get("status") == "success":
        print(f"  ✓ Got full stats for {name}")
        return data.get("data", {})
    else:
        print(f"  ✗ Couldn't get stats:", data.get("reason"))
        return None

# Indian legends to search
players_to_fetch = [
    "Virat Kohli",
    "MS Dhoni",
    "Rohit Sharma",
    "Sachin Tendulkar",
    "Jasprit Bumrah",
    "Sourav Ganguly"
]

all_players = {}

for name in players_to_fetch:
    print(f"\nSearching for {name}...")
    
    # Step 1: search to get correct ID
    player = search_player(name)
    
    if player:
        player_id = player.get("id")
        
        # Step 2: get full info using correct ID
        info = get_player_info(player_id, name)
        
        if info:
            all_players[name] = info

# Save
with open("data/india_players.json", "w") as f:
    json.dump(all_players, f, indent=2)

print("\n✓ All saved to data/india_players.json!")