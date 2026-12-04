prices = [120.5, 98.0, 143.25, 110.0]
no_prices = []

def price_stats(prices):
    if len(prices) == 0:
        raise ValueError("There are no prices in the given list")
    total = 0
    min_price = 1e9
    max_price = -1e9
    for price in prices:
        total += price
        min_price = min(price,min_price)
        max_price = max(price,max_price)
    avg = total/len(prices)
    return avg, min_price, max_price

def price_stats_short(prices):
    if len(prices) == 0:
        raise ValueError("There are no prices in the given list")
    avg = sum(prices)/len(prices)
    min_price = min(prices)
    max_price = max(prices)
    return avg, min_price, max_price


try:
    avg, min_price, max_price = price_stats_short(prices)
    print(f"Average: {avg:.2f}\nMinimum Price: {min_price:.2f}\nMaximum Price: {max_price:.2f}")
except ValueError as e:
    print(e)
