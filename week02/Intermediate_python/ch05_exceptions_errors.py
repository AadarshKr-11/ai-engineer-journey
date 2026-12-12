# 1. else and finally. Write a function read_price(text) that converts a string to a float, with all four blocks:

# try: convert it
# except ValueError: print "Not a number"
# else: runs only if no error happened. Print "Converted OK"
# finally: runs always. Print "Done"

# Call it with "12.5" and with "abc", and look at which blocks run each time.

def read_price(text):
    try:
        result = float(text)
        print(result)
    except ValueError as e:
        print(e)
    else:
        print("Converted OK")
    finally:
        print("Done")

read_price("12.5")
read_price("abc")

# 2. Your own exception class. Create:
# Write a function find_price(prices, drug) that raises DrugNotFoundError(f"{drug} not in price list") when the drug is missing.
# Call it in a try/except DrugNotFoundError as e: and print the message.

class DrugNotFoundError(Exception):
    pass

prices = {"Xelora": 1527.1, "Aspirin": 12.5, "Metformin": 8.4}
p = [("Xelora", 1527.1), ("Aspirin", 12.5), ("Metformin", 8.4)]
def find_price(prices,drug):
    assert isinstance(prices, dict), "prices must be dictionary"
    if drug not in prices:
        raise DrugNotFoundError(f"{drug} not in price list")
    return prices.get(drug)

try:
    result = find_price(prices, "xyz")
    print(result)
except DrugNotFoundError as e:
    print(f"Error: {e}")

# 3. Several except blocks. Write safe_divide(a, b) that catches ZeroDivisionError and TypeError separately,
#  with a different message for each. Test it with (10, 0) and (10, "2").

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Can't divide by zero")
    except TypeError:
        print("Both values must be numbers")

try:
    # result = safe_divide(10,0)
    result = safe_divide(10,"2")
    print(result)
except ZeroDivisionError as e:
    print(e)
except TypeError as e:
    print(e)

# 4. assert. In find_price, add assert isinstance(prices, dict), "prices must be a dictionary" at the top. 
# Call it with a list instead of a dictionary, and read the AssertionError

p = [("Xelora", 1527.1), ("Aspirin", 12.5), ("Metformin", 8.4)]

try:
    result = find_price(p, "xyz")
    print(result)
except DrugNotFoundError as e:
    print(f"Error: {e}")
except AssertionError as e:
    print(e)