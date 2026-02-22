import json
import os

os.makedirs("data", exist_ok=True)

# Load our saved player data
with open("data/india_players.json", "r") as f:
    players = json.load(f)

# Load our match data
with open("data/india_matches.json", "r") as f:
    matches = json.load(f)

chunks = []

# ---- CHUNK PLAYERS ----
for player_name, info in players.items():
    
    # Basic info chunk
    country = info.get("country", "India")
    role = info.get("role", "Unknown")
    bat_style = info.get("battingStyle", "")
    bowl_style = info.get("bowlingStyle", "")
    born = info.get("dateOfBirth", "")
    birth_place = info.get("placeOfBirth", "")

    basic_chunk = f"{player_name} is a cricket player from {country}. " \
                  f"Role: {role}. " \
                  f"Batting style: {bat_style}. " \
                  f"Bowling style: {bowl_style}. " \
                  f"Born on {born} in {birth_place}."

    chunks.append({
        "text": basic_chunk,
        "source": f"player_profile_{player_name}"
    })

    # Stats chunks — one per format
    stats = info.get("stats", [])
    
    # Group stats by matchtype
    formats = {}
    for stat in stats:
        fmt = stat.get("matchtype", "unknown")
        if fmt not in formats:
            formats[fmt] = {}
        formats[fmt][stat.get("stat")] = stat.get("value")

    for fmt, s in formats.items():
        stat_chunk = f"{player_name} {fmt.upper()} batting stats: " \
                     f"Matches: {s.get('m', 'N/A')}, " \
                     f"Innings: {s.get('inn', 'N/A')}, " \
                     f"Runs: {s.get('runs', 'N/A')}, " \
                     f"Highest Score: {s.get('hs', 'N/A')}, " \
                     f"Average: {s.get('avg', 'N/A')}, " \
                     f"Strike Rate: {s.get('sr', 'N/A')}, " \
                     f"100s: {s.get('100', 'N/A')}, " \
                     f"50s: {s.get('50', 'N/A')}."

        chunks.append({
            "text": stat_chunk,
            "source": f"player_stats_{player_name}_{fmt}"
        })

# ---- CHUNK MATCHES ----
for match in matches:
    name = match.get("name", "")
    status = match.get("status", "")
    date = match.get("date", "")
    venue = match.get("venue", "")
    teams = ", ".join(match.get("teams", []))

    match_chunk = f"Match: {name}. " \
                  f"Teams: {teams}. " \
                  f"Result: {status}. " \
                  f"Date: {date}. " \
                  f"Venue: {venue}."

    chunks.append({
        "text": match_chunk,
        "source": f"match_{match.get('id', '')}"
    })

# Save all chunks
with open("data/chunks.json", "w") as f:
    json.dump(chunks, f, indent=2)

print(f"✓ Created {len(chunks)} chunks!")
print("\nSample chunk:")
print(chunks[0]["text"])
print("\nAnother sample:")
print(chunks[1]["text"])
