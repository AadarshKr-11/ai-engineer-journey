# 1. Levels and the filter. Set up basicConfig with level=logging.INFO 
# and the format "%(asctime)s %(levelname)s %(message)s". 
# Log one message at each of the 5 levels: debug, info, warning, error, critical.

# Run it and see which ones appear.
# Change the level to logging.WARNING, run again, and note what disappears.
# Expected: at INFO, 4 lines (no debug); at WARNING, 3 lines.

# 2. Log to a file. Add filename="week02/app.log" to basicConfig, and run exercise 1 again.

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    filename="week02/app.log"
)

logging.debug("This one is hidden")
logging.info("Starting")
logging.warning("Attempt 1 failed, retrying")
logging.error("Could not reach openFDA")
logging.critical("API key missing")


# 3. Log an error with its traceback. Write a function that divides two numbers. 
# In the except ZeroDivisionError: block, use logging.exception("Division failed") instead of logging.error.

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError as e:
        logging.exception("Division failed")
    except TypeError as e:
        logging.error(e)

result = safe_divide(10,"2")
print(result)
result_0 = safe_divide(10,0)
print(result_0)
