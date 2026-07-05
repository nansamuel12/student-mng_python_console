import json
from pathlib import Path

def save_to_file(data, filename="students.txt"):
    """Save students list to file as JSON."""
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        print(f"✅ Data saved successfully to {filename}")
        return True
    except Exception as e:
        print(f"❌ Error saving file: {e}")
        return False

def load_from_file(filename="students.txt"):
    """Load students from JSON file."""
    try:
        path = Path(filename)
        if path.exists():
            with open(filename, "r", encoding="utf-8") as f:
                return json.load(f)
        else:
            print(f"📁 File {filename} not found. Starting with empty list.")
            return []
    except Exception as e:
        print(f"❌ Error loading file: {e}")
        return []