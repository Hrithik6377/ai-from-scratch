import json
from pathlib import Path

TEST_FILE= Path("day5_test.json")

def load_json_safe(path, default):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default
    except json.JSONDecodeError:
        return default

def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

settings = {"shop" : "cold drinks", "gst_rate": 0.18}
save_json(TEST_FILE, settings)

loaded= load_json_safe(TEST_FILE, {})
print("loaded settings:", loaded)

missing = load_json_safe(Path("does_not_exist.json"),[])
print("missing file fallback:", missing)
