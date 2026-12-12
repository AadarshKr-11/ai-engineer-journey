import requests
import logging
import json

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    filename="week02/retry.log"
)

def retry(func):
    def wrapper(*args, **kwargs):
        last_error = None
        for attempt in range(1,4):
            try:
                return func(*args, **kwargs)
            except requests.exceptions.RequestException as e:
                last_error = e
                logging.warning(f"Attempt {attempt} failed: {e}")
        raise last_error
    return wrapper

@retry
def get_drug_label(generic_name):
    base_url = "https://api.fda.gov/drug/label.json"
    params = {
        "search": f'openfda.generic_name:"{generic_name}"',
        "limit": 1
    }
    response = requests.get(base_url, params, timeout=10)
    status_code = response.status_code
    if status_code == 404:
        raise ValueError(f"Drug not found: {status_code}")
    elif status_code != 200:
        raise ValueError(f"Something went wrong: {status_code}")
    data = response.json()
    with open(f"week02/{generic_name}_label.json", "w") as file:
        json.dump(data,file,indent = 2)
    result = data["results"][0]
    openfda = result.get("openfda", {})
    brand_name = openfda.get("brand_name", ["Not available"])[0]
    indication = result.get("indications_and_usage", ["Not available"])[0][:200]
    return status_code, brand_name, indication

def call_get_drug_label(generic_name):
    try:
        status_code, brand_name, indication = get_drug_label(generic_name)
        logging.info(f"Fetched label for {generic_name}: {brand_name}")
        print(f"Status Code: {status_code}")
        print(f"Brand Name: {brand_name}")
        print(f"Indication: {indication}\n")
    except ValueError as e:
        logging.error(e)
    except requests.exceptions.RequestException as e:
        logging.error(f"Could not reach openFDA after 3 attempts: {e}")
    except KeyError as e:
        logging.error(f"Label for {generic_name} is missing the field {e}")

call_get_drug_label("metformin")
call_get_drug_label("aspirin")
call_get_drug_label("metform")
