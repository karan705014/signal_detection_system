import json

def load_local_data(file_path):
    try:
        with open(file_path, "r") as file:
            data = json.load(file)
        return data
    except Exception as e:
        print("Error loading data:", e)
        return []
