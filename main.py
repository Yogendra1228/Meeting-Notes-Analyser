import json
import requests

URL = "http://localhost:7071/api/meeting-insight"

notes = input("\nEnter Meeting Notes:\n\n")

response = requests.post(
    URL,
    json={
        "meeting_notes": notes
    }
)

if response.status_code != 200:
    print(response.text)
    exit()

result = response.json()

with open("result.json", "w", encoding="utf-8") as f:
    json.dump(result, f, indent=4)

print("\n========== SUMMARY ==========\n")
print(result["summary"])

print("\n========== ACTION ITEMS ==========\n")

for item in result["action_items"]:
    print(f"Task     : {item['task']}")
    print(f"Owner    : {item['owner']}")
    print(f"Deadline : {item['deadline']}")
    print()

print("========== RISKS ==========\n")

for risk in result["risks"]:
    print("-", risk)

print("\n========== BLOCKERS ==========\n")

for blocker in result["blockers"]:
    print("-", blocker)

print("\n========== DEPENDENCIES ==========\n")

for dependency in result["dependencies"]:
    print("-", dependency)

print("\nResult saved to outputs/result.json")