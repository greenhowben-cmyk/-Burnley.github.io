import json
import os
import urllib.request
import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOKEN = os.environ["FOOTBALL_DATA_TOKEN"]

# Burnley FC team ID
TEAM_ID = 328

# Check completed home matches since the recorded win
data_file = ROOT / "last-win.json"

with open(data_file) as f:
    previous = json.load(f)

last_date = previous["date"]

url = (
    f"https://api.football-data.org/v4/teams/{TEAM_ID}/matches"
    f"?status=FINISHED&venue=HOME&limit=100"
)

request = urllib.request.Request(
    url,
    headers={"X-Auth-Token": TOKEN}
)

with urllib.request.urlopen(request, timeout=30) as response:
    data = json.load(response)

matches = data.get("matches", [])

latest = previous.copy()

for match in matches:

    if match.get("homeTeam", {}).get("id") != TEAM_ID:
        continue

    if match.get("status") != "FINISHED":
        continue

    score = match.get("score", {}).get("fullTime", {})

    home = score.get("home")
    away = score.get("away")

    if not isinstance(home, int) or not isinstance(away, int):
        continue

    if home > away:

        match_date = match["utcDate"][:10]

        if match_date > latest["date"]:

            latest = {
                "date": match_date,
                "opponent": match["awayTeam"]["name"],
                "score": f"{home}-{away}"
            }

latest["checkedAt"] = datetime.datetime.now(
    datetime.timezone.utc
).isoformat()

with open(data_file, "w") as f:
    json.dump(latest, f, indent=2)

print(f"Checked {len(matches)} home matches")
print(f"Last recorded home win: {latest['date']}")
print("Update completed")
print("\nMATCHES RETURNED BY API:")

for match in matches:
    print(
        match["utcDate"][:10],
        match["homeTeam"]["name"],
        "vs",
        match["awayTeam"]["name"],
        match["score"]["fullTime"]
    )
