import json

def compare_schemas(old_path, new_path):
    with open(old_path) as f1, open(new_path) as f2:
        old, new = json.load(f1), json.load(f2)
    return [col for col in new if col not in old]
