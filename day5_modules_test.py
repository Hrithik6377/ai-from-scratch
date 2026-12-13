from pathlib import Path
from storage import load_json_safe, save_json

catalog= load_json_safe(Path("catalog.json"), {})
print("loaded catalog: ", catalog)

profile_file= Path("day5_profile.json")
save_json(profile_file, {"status": "active", "day": 5})

loaded_profile= load_json_safe(profile_file, {})
print("loaded profile:", loaded_profile)

saved_orders= load_json_safe(Path("orders.json"),[])
print("saved orders are:",len(saved_orders))
