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
    def __init__(self, discount_pct = 0, prices = None):
        super().__init__(prices)
        self.discount_pct = discount_pct

    @property
    def discount_pct(self):
        return self._discount_pct

    @discount_pct.setter
    def discount_pct(self, value):
            if not 0 <= value <= 100:
                raise ValueError(f"Discount must be between 0 and 100, got {value}")
            self._discount_pct = value
    
    @property
    def most_expensive(self):
        return max(self.prices, key=self.prices.get)

    def discounted_price(self, sku):
        curr_price = self.get(sku)
        disc_price = round(curr_price * (1-self.discount_pct/100),2)
        return disc_price

    def add(self, sku, price):
        if self.is_valid_price(price) and price > 10000:
            raise ValueError(f"{price} is valid but over 10,000")
        super().add(sku, price)

# Create a hospital price list with 10% discount
h = HospitalPriceList(discount_pct=10, prices={"A": 100.0, "B": 500.0})

print(f"Discount: {h.discount_pct}")
h.discount_pct = 8
print(f"Discount: {h.discount_pct}")
print(f"Most expensive SKU: {h.most_expensive}")
print(f"Discounted Price of SKU B: {h.discounted_price("B")}")