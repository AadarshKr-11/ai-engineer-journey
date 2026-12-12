# 1. Python → JSON string → Python.
# Convert it to a JSON string with json.dumps, and print it. What do True and None become?
# Convert it back with json.loads, and check it equals the original.
# 2. Pretty printing. Print drug again with json.dumps(drug, indent=2).
import json

drug = {"name": "Xelora", "price": 1527.1, "available": True, "warnings": None}

drug_json = json.dumps(drug, indent=2)
print(drug_json)

drug_original = json.loads(drug_json)
print(drug_original)

# 3. Save to and read from a file.

# Save a list of 3 drug dictionaries to week02/drugs.json with json.dump, inside a with open(..., "w") block.
# Open the file in VS Code and look at it.
# Read it back with json.load, and print the second drug's name.

with open("week02/drugs.json", "w") as file:
    json.dump(drug, file, indent=2)

with open("week02/drugs.json", "r") as file:
    drug_from_json = json.load(file)
    print(drug_from_json)

# 4. What JSON can't store.

# Try json.dumps({("Germany", "Xelora"): 1527.1}), with a tuple as the key. Read the error.
# Try json.dumps({"countries": {"Germany", "France"}}), with a set as the value. Read the error.
# Fix the second one by converting the set to a list first.
# This is why your PriceList with tuple keys can't be saved to JSON directly, as I mentioned when you chose tuples.

import json

# Tuple as a key
try:
    json.dumps({("Germany", "Xelora"): 1527.1})
except TypeError as e:
    print("Tuple key:", e)

# Set as a value
try:
    countries = {"Germany", "France"}
    sorted(countries)
    json.dumps({"countries": list(countries)})
except TypeError as e:
    print("Set value:", e)