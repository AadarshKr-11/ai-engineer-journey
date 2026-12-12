from collections import Counter, defaultdict, namedtuple, deque
import csv

# 1. Counter: count drugs. Read the CSV with csv.DictReader and count how many rows each drug has.

# Expected: Counter({'Xelora': 3, 'Aspirin': 3})
# Then print the most common drug using .most_common(1).

path = "week01/prices.csv"

try:
    with open(path) as csvfile:
        reader = csv.DictReader(csvfile)
        price_list = []
        for row in reader:
            price_list.append(row["drug"])
        count_drugs = Counter(price_list)
        print(count_drugs)
        most_common_drug = count_drugs.most_common(1)
        print(most_common_drug)
except ValueError as e:
    print(e)


# 2. Counter: count words. Count the words in this sentence, and print the 2 most common:

text = "take aspirin with water take aspirin after food"

words = text.split()
count_words = Counter(words)
print(count_words)

# 3. defaultdict(list): group prices by country. Build {"Germany": [1527.1, 12.5], "France": [1310.4, 9.8], "Italy": [11.2]}. 
# Skip Italy's empty price.

# Try it once with a normal dictionary first: you'll get a KeyError the first time you append to a country that isn't there yet. 
# Then switch to defaultdict(list) and see why it exists.

# normal dictionary and fixing the error old way ---- 
try:
    with open(path) as csvfile:
        grouped = {}
        reader = csv.DictReader(csvfile)
        for row in reader:
            price = row["price"]
            if price == "":
                continue
            country = row["country"]
            if country not in grouped:
                grouped[country] = []
            grouped[country].append(float(price))
        print(grouped)
except KeyError as e:
    print(f"KeyError: {e}")


# defaultdict to fix the error
with open(path) as csvfile:
    grouped = defaultdict(list)
    reader = csv.DictReader(csvfile)
    for row in reader:
        price = row["price"]
        if price == "":
            continue
        country = row["country"]
        grouped[country].append(float(price))
    print(dict(grouped))


# 4. namedtuple: readable rows. Create Row = namedtuple("Row", ["country", "drug", "price"]), then make one row:
# -> Print r.drug and r.price, using names instead of r[1] and r[2].
# -> Turn every CSV row (with a valid price) into a Row, put them in a list, and print the drug of the most expensive row.

Row = namedtuple("Row", ["country", "drug", "price"])
r = Row("Germany", "Xelora", 1527.1)
print(r)
print(r.country)
print(r.drug)
print(r.price)

with open(path) as csvfile:
    reader = csv.DictReader(csvfile)
    rows = []
    for row in reader:
        country = row["country"]
        drug = row["drug"]
        price = row["price"]
        if price == "":
            continue
        r = Row(country, drug, float(price))
        rows.append(r)
    print(rows)
    expensive_drug = max(rows, key= lambda row:row.price)
    print(expensive_drug.drug)

# 5. deque: recent history. A deque with maxlen keeps only the latest items, which is perfect for "the last N things":
# Append these drug searches one at a time: "Xelora", "Aspirin", "Metformin", "Ibuprofen". Print history after each one.


history = deque(maxlen=3)
print(history)
history.append("Xelora")
print(history)
history.append("Aspirin")
print(history)
history.append("Metformin")
print(history)
history.append("Ibuprofen")
print(history)
history.appendleft("xyz")
print(history)
history.popleft()
print(history)