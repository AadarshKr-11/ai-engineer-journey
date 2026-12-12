rows = [("Xelora", "Germany", 1527.1), ("Aspirin", "France", 9.8),
        ("Aspirin", "Italy", 11.2), ("Metformin", "Germany", 8.4)]
prices = {"Xelora": 1527.1, "Aspirin": 12.5, "Metformin": 8.4}

# 1. sorted with a lambda. Sort rows by price from highest to lowest. Hint: reverse=True.

print(rows)
sorted_rows = sorted(rows, key=lambda row:row[2], reverse=True)
print(sorted_rows)

# 2. Sort by two things. Sort rows by country first, then by price. 
# Hint: a lambda can return a tuple, lambda row: (row[1], row[2]), and Python compares tuples item by item.

double_sort_rows = sorted(rows, key=lambda row: (row[1], row[2]))
print(double_sort_rows)

# 3. map. Use map with a lambda to make a list of all prices from rows with 18% tax added, rounded to 2 decimals.
#  Wrap it in list(...) to see the result.

price_with_tax = map(lambda row:round(row[2]*1.18,2), rows)
print(list(price_with_tax))

# 4. filter. Use filter with a lambda to keep only the rows from Germany.
germany_rows = filter(lambda row: row[1]=="Germany", rows)
print(list(germany_rows))

# 5. Sort a dictionary by value. Print prices as a list of (drug, price) pairs, from cheapest to most expensive. 
# Hint: sorted(prices.items(), key=lambda item: ...).

sorted_prices = sorted(prices.items(), key=lambda item: item[1])
print(sorted_prices)