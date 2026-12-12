import csv
import time
import sys
# 1. yield and next() by hand. Write countdown(n) that yields n, n−1, … 1. Then, without a loop:

def countdown(n):
    while(n > 0):
        yield n
        n -= 1

gen = countdown(6)
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))

# 2. Read a file lazily. Write valid_rows(path), a generator that reads prices.csv and yields only rows with a price,
#  as (country, drug, float(price)) tuples. Loop over it and print each row. Italy's Xelora should be skipped.
path = "week01/prices.csv"

def valid_rows(path):
    with open(path) as file:
        reader = csv.DictReader(file)
        for row in reader:
            country = row['country']
            price = row['price']
            drug = row['drug']
            if price == "":
                print(f"Skipping row: {country}, {drug} (no price)")
                continue
            print(f"  [generator] reading {drug} in {country}")
            # time.sleep(1)
            yield country, drug, float(price)

for country, drug, price in valid_rows("week01/prices.csv"):
    print(country, drug, price)

# 3. Memory: a list vs a generator.
squares_list = [x*x for x in range(1000000)]
squares_gen = (x*x for x in range(1000000))
print(sys.getsizeof(squares_list))
print(sys.getsizeof(squares_gen))
print(sum(squares_gen))
print(sum(squares_list))
print(sum(squares_gen)) 

# 4. Fake streaming, a preview of week 8. Write fake_llm_stream(text) that yields one word at a time, with time.sleep(0.2)
#  between words. Print them like a chat app:

def fake_llm_stream(text):
    words = text.split()
    for word in words:
        time.sleep(0.2)
        yield word

answer = (
    "Metformin is a medicine used to treat type 2 diabetes. "
    "It lowers blood sugar by reducing the amount of glucose the liver releases "
    "and by helping the body respond better to insulin. "
    "Common side effects include nausea, diarrhoea and stomach upset, "
    "which often improve after the first few weeks. "
    "Always follow your doctor's advice and read the label before use."
)

for word in fake_llm_stream(answer):
    print(word, end=" ", flush=True)
print()
