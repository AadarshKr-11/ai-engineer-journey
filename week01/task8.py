import requests

def retry(func):
    def wrapper(*args, **kwargs):
        last_error = None
        for attempt in range(1,4):
            try:
                return func(*args, **kwargs)
            except requests.exceptions.RequestException as e:
                last_error = e
                print(f"Attempt {attempt} failed: {e}")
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
        raise ValueError(f"Error: {status_code} Drug not found")
    elif status_code != 200:
        raise ValueError(f"Error: {status_code}")
    data = response.json()
    url = response.url
    brand_name = data["results"][0]["openfda"]["brand_name"][0]
    indication = data["results"][0]["indications_and_usage"][0][:200]
    return brand_name, indication

def call_get_drug_label(generic_name):
    try:
        brand_name, indication = get_drug_label(generic_name)
        print(f'Brand Name: {brand_name}\n')
        print(f'Indication: {indication}\n')
    except ValueError as e:
        print(f"Drug not found:\n{e}")
    except requests.exceptions.RequestException as e:
        print(f"Could not reach openFDA after 3 attempts:\n{e}")


call_get_drug_label("aspirin")
call_get_drug_label("ibuprofen")
call_get_drug_label("notarealdrug")