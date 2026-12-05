class PriceList:
    currency = "EUR"
    no_of_instances = 0
    def __init__(self, prices = None):
        self.prices = prices if prices is not None else {}
        PriceList.no_of_instances += 1

    def add(self, sku, price):
        self.prices[sku] = price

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

print(PriceList.no_of_instances)

price_list = PriceList()

print(PriceList.no_of_instances)

new_price_list = PriceList()

price_list.add("SKU1", 100.0)
price_list.add("SKU2", 250.0)
new_price_list.add("SKU4", 70.0)
new_price_list.add("SKU2", 257.0)

print(PriceList.no_of_instances)

# Before currency change for pricelist
print(price_list.currency)
print(new_price_list.currency)
print(PriceList.currency)

price_list.currency = "USD"

# After currency change for pricelist
print(price_list.currency)
print(new_price_list.currency)
print(PriceList.currency)

# To check what is inside each object
print(price_list.__dict__)
print(new_price_list.__dict__)
