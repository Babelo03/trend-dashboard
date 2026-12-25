import json, datetime

path = "3d-control/data.json"

with open(path) as f:
    data = json.load(f)

data["last_update"] = datetime.datetime.now().isoformat()

with open(path, "w") as f:
    json.dump(data, f, indent=2)

print("Aggiornato:", data["last_update"])
