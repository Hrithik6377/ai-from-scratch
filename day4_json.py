import json
from pathlib import Path

file_path = Path("sample.json")

catalog = {
    'cola': 40,
    'sprite': 35,
    'maaza': 45
    }

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(catalog, f, indent=2)

print("1. saved catalog to sample.json")

with open(file_path, "r", encoding="utf-8") as f:
    loaded_catalog= json.load(f)

print("2. loaded from disk: ", loaded_catalog)
print("type:", type(loaded_catalog))
print("math check(2 colas):", loaded_catalog["cola"]*2)

json_text = json.dumps(catalog)
print("\n3. as json string:", json_text)
print("type:", type(json_text))

back_to_dict = json.loads(json_text)
print(" back to dict (sprite price):", back_to_dict["sprite"])

def load_json_safe(path, default):
    try:
        with open(path,"r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default
    except json.JSONDecodeError:
        return default

missing_orders = load_json_safe(Path("orders_test.json"),[])
print("\n4. safe load of missing file:", missing_orders)