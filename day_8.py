import json
import os

inputfile = "nesteddata.json"
outputfile = "flattendData.json"

def flattenJson(data, sep=".", parentkey=''):
    items = {}

    if isinstance(data, dict):
        for k, v in data.items():
            fullKey = f"{parentkey}{sep}{k}" if parentkey else k
            items.update(flattenJson(v, sep=sep, parentkey=fullKey))
    elif isinstance(data, list):
        for idx, item in enumerate(data):
            fullKey = f"{parentkey}{sep}{idx}" if parentkey else str(idx)
            items.update(flattenJson(item, sep=sep, parentkey=fullKey))
    else:
        items[parentkey] = data

    return items

def main():
    if not os.path.exists(inputfile):
        print("No file found.")
        return

    try:
        with open(inputfile, "r", encoding="utf-8") as f:
            data = json.load(f)

        sep = input("Enter your separator (like '.' or '-'): ").strip() or '.'
        flattened = flattenJson(data, sep=sep)

        with open(outputfile, 'w', encoding="utf-8") as f:
            json.dump(flattened, f, indent=2)

        print(f"Flattened JSON saved to {outputfile}")
    except Exception as e:
        print("Failed to flatten the data:", e)

if __name__ == "__main__":
    main()
