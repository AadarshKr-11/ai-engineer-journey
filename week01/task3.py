import csv
PATH = "week01/prices.csv"

def average_price_by_country(path):
    with open(path) as csvfile:
        reader = csv.DictReader(csvfile)
        price_total = {}
        price_count = {}
        average = {}
        for row in reader:
            country = row['country']
            if row['price'] == "":
                print(f"Skipping row: {country}, {row['drug']} (no price)")
                continue
            price_total[country] = price_total.get(country, 0) + float(row['price'])
            price_count[country] = price_count.get(country, 0) + 1

        for country, total in price_total.items():
            average[country] = total/price_count[country]
        return average
average = average_price_by_country(PATH)
for country, avg in average.items():
    print(f"{country}: {avg:.2f}")