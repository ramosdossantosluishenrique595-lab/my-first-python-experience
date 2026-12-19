import json
from pathlib import Path

payload = {"user": "Luís", "active": True}

text = json.dumps(payload, indent=2)

with Path("user.json").open("w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2)

with Path("user.json").open("r", encoding="utf-8") as f:
    data = json.load(f)