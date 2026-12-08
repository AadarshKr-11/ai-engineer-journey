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

    def __repr__(self):
        return "{}(prices = {})".format(type(self).__name__ ,self.prices)

    def __str__(self):
        return "{} with {} items".format(type(self).__name__ ,len(self.prices))

    def __len__(self):
        return len(self.prices)

    def __add__(self, other):
        """Return a new PriceList with both lists' prices.
            If a SKU is in both, the price from `other` (the right side) wins."""
        
        combined_prices = self.prices | other.prices
        combined = PriceList(combined_prices)
        return combined
        

class HospitalPriceList(PriceList):
    def __init__(self, discount_pct=0, prices = None):
        super().__init__(prices)
        self.discount_pct = discount_pct

    def discounted_price(self, sku):
        curr_price = self.get(sku)
        disc_price = curr_price * (1-(self.discount_pct/100))
        return disc_price

    def add(self, sku, price):
        if self.is_valid_price(price) and price > 10000:
            raise ValueError(f"{price} is valid but over 10,000")
        super().add(sku, price)

a = PriceList({"SKU1": 100.0, "SKU2": 200.0})
b = PriceList({"SKU2": 250.0, "SKU3": 300.0})

# __str__ and __repr__ should give different text
print(str(a))
print(repr(a))
assert str(a) != repr(a)

# __len__
assert len(a) == 2
assert len(b) == 2

# __add__ returns a new PriceList with everything
c = a + b
assert isinstance(c, PriceList)
assert len(c) == 3                      # SKU1, SKU2, SKU3
assert c.get("SKU1") == 100.0
assert c.get("SKU3") == 300.0

# duplicate SKU: the right side wins
assert c.get("SKU2") == 250.0
assert (b + a).get("SKU2") == 200.0     # order matters

# a and b must NOT change
assert len(a) == 2 and a.get("SKU2") == 200.0
assert len(b) == 2 and b.get("SKU2") == 250.0

# the child class gets the dunder methods for free
h = HospitalPriceList(discount_pct=10, prices={"SKU9": 50.0})
print(h)
assert len(h) == 1

print("All Part 5 tests passed")
help(PriceList.__add__)









