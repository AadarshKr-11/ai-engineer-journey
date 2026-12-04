last_month = {"SKU1": 0, "SKU2": 250, "SKU3": 80.0, "SKU4": 40.0}
this_month = {"SKU1": 105.0, "SKU2": 320.0, "SKU4": 30.0, "SKU5": 60.0}

def compare_prices(last_month, this_month):
    big_changes = {}
    zero_price_sku = []
    for sku, price in last_month.items():
        if sku in this_month:
            if price == 0:
                zero_price_sku.append(sku)
                continue
            change = (this_month[sku] - price) * 100 / price
            if abs(change) > 20:
                big_changes[sku] = change
    added = set(this_month) - set(last_month)
    removed = set(last_month) - set(this_month)
    return added, removed, zero_price_sku, big_changes

added, removed, zero_price_sku, big_changes = compare_prices(last_month, this_month)

for sku in added:
    print(f"Added: {sku}")
for sku in removed:
    print(f"Removed: {sku}")
for sku in zero_price_sku:
    print(f"Zero price SKU: {sku}")
print("Big changes:")
for sku, change in big_changes.items():
    print(f"{sku}: {change:+.1f}%")
            