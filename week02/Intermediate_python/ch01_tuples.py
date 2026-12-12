# 1. Create and read. Make record = ("Xelora", "Germany", 1527.1). Print the drug, the country and the price using indexes,
# then print the last item using a negative index.

record = ("Xelora", "Germany", 1527.1)
# record2 = tuple(["Xelora", "Germany", 1527.1])
# record3 = "Xelora", "Germany", 1527.1

print(record)
# print(record2)
# print(record3)

print(record[0])
print(record[1])
print(record[2])
print(record[-1])
print(record[::2])
print(record[::-1])

# 2. Unpack. Unpack record into drug, country, price in one line, and print a sentence using all three.

name, country, price = record
print(f"Drug {name} in {country} has price {price}")

# 3. Try to change it. Try record[2] = 1600.0 inside a try/except, and print the error message. What error type is it? - TypeError
try:
    record[2] = 1600.0
except TypeError as e:
    print(e)

# 4. Return several values. Write a function price_stats(prices) that takes a list of prices and returns three values: the minimum, 
# the maximum and the average. Call it on [1527.1, 1310.4, 12.5, 9.8] and unpack the result into three variables.

prices = [1527.1, 1310.4, 12.5, 9.8]

def price_stats(prices):
    min_price = min(prices)
    max_price = max(prices)
    avg_price = sum(prices)/len(prices)
    return min_price, max_price, avg_price

min_price, max_price, avg_price = price_stats(prices)
print(f"Min: {min_price}, Max: {max_price} and Avg: {avg_price}")

# 5. Tuples as dictionary keys. Build this dictionary, then print Aspirin's price in France:

prices = {("Germany", "Xelora"): 1527.1, ("France", "Aspirin"): 9.8}

for (country, drug), price in prices.items():
    print(f"{drug} in {country}: {price}")

print(prices[("France", "Aspirin")])

# 6. List of tuples (like database rows).
# Sort the rows by price using sorted with key=lambda ....
# Print only the Aspirin rows.

rows = [("Xelora", "Germany", 1527.1), ("Aspirin", "France", 9.8),("Aspirin", "Italy", 11.2)]
sorted_rows = sorted(rows, key = lambda row:row[2])
print(rows)
print(sorted_rows)
aspirin_rows = [row for row in rows  if row[0] == "Aspirin"]
print(aspirin_rows)

# 7. Swap. Set a = "cheap" and b = "expensive", swap them in one line, and print both.
a = "cheap"
b= "expensive"

print(a,b)
a, b = b, a
print(a,b)
