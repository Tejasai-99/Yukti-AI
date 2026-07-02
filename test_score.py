import json
import scorer

print("Loaded from:", scorer.__file__)

with open("src/candidates.jsonl", "r", encoding="utf-8") as f:
    first = json.loads(next(f))

print(first["candidate_id"])
print("Behavior Score:", scorer.behavioral_score(first))