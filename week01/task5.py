class PriceList:
    def __init__(self, prices = None):
        self.prices = prices if prices is not None else {}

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

price_list = PriceList()
new_price_list = PriceList()

price_list.add("SKU1", 100.0)
price_list.add("SKU2", 250.0)

print(price_list.get("SKU1"))
print(price_list.percent_change("SKU1", 120.0))

try:
    print(price_list.get("SKU9"))
except KeyError as e:
    print(e) 

# print(new_price_list.get("SKU1"))   // If we are initializing the prices in __init__ with {} then every class object we initialize will have the same SKUs
