import json

def load_json_safe(path, default):
    try:
        with open(path,"r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default
    except json.JSONDecodeError:
        return default

def save_json(path, data):
    with open(path,"w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        