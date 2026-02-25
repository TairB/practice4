import json
# Parse JSON
s = '{"name": "Ali", "age": 20}'
data = json.loads(s)
print(data["name"])

# Python to JSON
d = {"city": "Almaty"}
j = json.dumps(d)
print(j)

# Write file
with open("data.json", "w") as f:
    json.dump(d, f)

# Read file
with open("data.json", "r") as f:
    loaded = json.load(f)

print(loaded)