prices = {"Xelora": 1527.1, "Aspirin": 12.5, "Metformin": 8.4}
print(prices)

# 1. Read safely. Print the price of "Aspirin", then of "Ibuprofen" using .get() with a default of 0.

# ----- Get ---------
print(prices["Xelora"])
print(f"Xelora: {prices["Xelora"]}")
print(f"Xelora: {prices.get("Xelora")}")
print(prices.get("Ibuprofen",0))

# 2. Add, change and remove.

# Add "Ibuprofen": 6.2.
# Change Aspirin to 13.0.
# Remove Metformin with .pop(), and print the value it returns.

# ----- Add ---------
print(f"Ibuprofen: {prices.get("Ibuprofen")}")
prices["Ibuprofen"] = 6.2
print(prices)
print(f"Ibuprofen: {prices.get("Ibuprofen")}")

# ----- Change ---------
print(f"Aspirin: {prices.get("Aspirin")}")
prices["Aspirin"] = 13.0
print(f"Aspirin: {prices.get("Aspirin")}")

# ----- Delete ---------
print(prices)
deleted_drug = prices.pop("Metformin")
# prices.popitem()
# del prices["Metformin"]
print(deleted_drug)
print(prices)

# 3. Loop three ways. Print:

# just the drug names, with .keys()
# just the prices, with .values()
# each pair as "Xelora costs 1527.1", with .items()

for key in prices.keys():
    print(key)

for value in prices.values():
    print(value)

for key, value in prices.items():
    print(f"({key}: {value})")

# 4. Total and maximum. Print the total of all prices, and the drug with the highest price. Use max with key=, like you did in most_expensive.
total = sum(prices.values())
print(total)

most_expensive = max(prices, key=prices.get)
print(most_expensive)

least_expensive = min(prices, key=prices.get)
print(least_expensive)


# 5. Merge. You have new_prices = {"Aspirin": 14.0, "Paracetamol": 3.1}. Merge it into prices with .update().

new_prices = dict(Aspirin = 14.0, Paracetamol = 3.1)
print(prices)
prices.update(new_prices)
print(prices)

# 6. Dictionary comprehension. Make a new dictionary with every price increased by 10%, rounded to 2 decimals, in one line.

new_dict = {key: round(value*1.1,2) for key, value in prices.items()}
print(new_dict)

# 7. Filter with a comprehension. Make a new dictionary with only the drugs under 10, in one line.
filtered_dict = {key: value for key, value in prices.items() if value < 10}

print(filtered_dict)

# 8. Nested dictionary
# Print Aspirin's price.
# Print how many countries sell Xelora.
# Add "Spain" to Xelora's countries.
# Print every drug that's sold in "Italy".

drugs = {
    "Xelora":  {"price": 1527.1, "countries": ["Germany", "France"]},
    "Aspirin": {"price": 12.5,   "countries": ["Germany", "France", "Italy"]},
}
print(drugs)
print(drugs["Aspirin"]["price"])
print(len(drugs["Xelora"]["countries"]))
drugs["Xelora"]["countries"].append("Spain")
print(drugs)
for name, info in drugs.items():
    if "Italy" in info.get("countries",[]):
        print(name)