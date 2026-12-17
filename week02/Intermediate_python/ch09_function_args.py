# 1. Positional vs keyword arguments. Write describe_drug(name, country, price) that prints 
# "Xelora in Germany costs 1527.1". Call it three ways:

# all positional: describe_drug("Xelora", "Germany", 1527.1)
# all keyword, in a different order: describe_drug(price=1527.1, name="Xelora", country="Germany")
# mixed: describe_drug("Xelora", price=1527.1, country="Germany")

# Then try describe_drug(name="Xelora", "Germany", 1527.1) and read the error. Rule to discover: 
# positional arguments must come before keyword ones.

def describe_drug(name:str, country:str, price:float) -> None:
    print(f"{name} in {country} costs {price}")

describe_drug("Xelora", "Germany", 1527.1)
describe_drug(price = 1429.7, name = "Xelora", country = "Italy")
describe_drug("Xelora", country = "Italy", price = 1429.7)
# describe_drug(name = "Xelora", "Italy", 1429.7)

# 2. Default values. Write apply_discount(price, discount_pct=10) that returns the discounted price. 
# Call it with and without the discount: apply_discount(100) → 90.0, apply_discount(100, 25) → 75.0.

def apply_discount(price: float, discount_pct: float = 10) -> float:
    return price * (1-(discount_pct/100))

print(apply_discount(100))
print(apply_discount(100,25))

# 3. Keyword-only arguments. Change exercise 2 so discount_pct must be given by name:

def apply_discount(price:float, *, discount_pct:float = 10) -> float:
    return price * (1-(discount_pct/100))

print(apply_discount(100))
# apply_discount(100, 25)
print(apply_discount(100,discount_pct=25))

# 4. Mutable argument: the caller changes. Write add_history(messages, user_text) that 
# appends {"role": "user", "content": user_text} to messages and returns nothing.

def add_history(messages: list[dict], user_text: str) -> None:
    messages.append({
        "role": "user",
        "content": user_text
    })

def add_history_safe(messages: list[dict], user_text: str) -> list[dict]:
    history1 = messages + [{
        "role": "user",
        "content": user_text
    }]
    return history1

history = [{"role": "system", "content": "You are helpful."}]
history0 = [{"role": "system", "content": "You are helpful."}]
print(history)
add_history(history, "What is metformin?")
print(history)
print(len(history))
print(history0)
new_history = add_history_safe(history0, "What is metformin?")
print(history0)
print(new_history)
print(len(history0))
print(len(new_history))

# 5. The mutable default bug. Type this and run it:

def add_item(item, basket=[]):
    basket.append(item)
    return basket

print(add_item("Xelora"))
print(add_item("Aspirin"))

def add_item_none(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket

print(add_item_none("Xelora"))
print(add_item_none("Aspirin"))