import csv
class PriceList:
    currency = "EUR"
    no_of_instances = 0
    def __init__(self, prices = None):
        self.prices = prices if prices is not None else {}
        PriceList.no_of_instances += 1

    def add(self, sku, price):
        if self.is_valid_price(price):
            self.prices[sku] = price
        else:
            raise ValueError(f"{price} is not a valid price")

    def get(self, sku):
        if sku not in self.prices:
            raise KeyError(f"{sku} not found")
        return self.prices[sku]
    
    def percent_change(self, sku, new_price):
        old_price = self.get(sku)
        if old_price == 0:
            raise ValueError(f"current price of {sku} is 0")
        percent = (new_price - old_price) * 100 / old_price
        return percent

    @classmethod
    def set_currency(cls, currency):
        cls.currency = currency

    @classmethod
    def from_csv(cls, path):
        with open(path) as csv_file:
            reader = csv.DictReader(csv_file)
            price_list = cls()
            for row in reader:
                try:
                    price = float(row['price'])
                    country_drug = (row['country'], row['drug'])
                    price_list.add(country_drug, price)
                except ValueError as e:
                    print(f"Skipping {row['drug']} in country {row['country']}: {e}")
            return price_list

    @staticmethod
    def is_valid_price(price):
        if isinstance(price, (int,float)) and price >= 0:
            return True
        return False


price_list = PriceList()
new_price_list = PriceList()

price_list.add("SKU1", 100.0)
price_list.add("SKU2", 250.0)
new_price_list.add("SKU4", 70.0)
new_price_list.add("SKU2", 257.0)

# price_list.add("SKU9", -5) checking the static method 

from_csv_price_list = PriceList.from_csv("week01/prices.csv")
print(from_csv_price_list.__dict__)

PriceList.set_currency("USD")
print(price_list.currency, new_price_list.currency, from_csv_price_list.currency)


