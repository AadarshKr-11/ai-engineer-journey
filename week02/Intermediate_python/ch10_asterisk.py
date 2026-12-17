# 1. *args: any number of positional arguments. Write total_price(*prices) that 
# returns the sum of however many prices are passed in:

def total_price(*prices) -> float:
    print(type(prices))
    return sum(prices)

print(total_price(1527.1, 12.5, 8.4))
print(total_price(10, 20))

# 2. **kwargs: any number of keyword arguments. Write build_body(model, messages, **settings) that 
# returns a dictionary with model, messages, and every extra setting merged in. Then call it:

def build_body(model: str, messages: list[dict], **settings) -> dict:
    return {
        "model": model,
        "messages": messages,
        **settings
    } 

body = build_body("gpt-6-luna", [...], max_completion_tokens=100, reasoning_effort="low")
print(body)

# 3. Unpacking into a function call.

def describe_drug(name: str, country: str, price: str) -> None:
    print(f"{name} in {country} costs {price}")

row = ("Xelora", "Germany", 1527.1)
info = {"name": "Aspirin", "country": "France", "price": 9.8}

describe_drug(*row)
describe_drug(**info)

# 4. Merging dictionaries with **.
defaults = {"model": "gpt-6-luna", "max_completion_tokens": 200, "reasoning_effort": "low"}
overrides = {"reasoning_effort": "medium"}

new_dict = {**defaults, **overrides}
print(new_dict)

# Unpacking with * in an assignment.
messages = ["system", "user1", "assistant1", "user2"]
first, *rest = messages
*earlier, last = messages

print(first)
print(rest)
print(earlier)
print(last)