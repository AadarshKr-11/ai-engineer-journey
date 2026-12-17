from dotenv import load_dotenv
import os
import requests
import logging
import time
from functools import wraps

class RetryableAPIError(Exception):
    pass

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    filename="week02/api_call_retry.log"
)

load_dotenv()

openai_key = os.getenv("OPENAI_API_KEY") 

def retry(func):
    @wraps(func)
    def wrapper(*arg, **kwargs):
        last_error = None
        for attempt in range(1,4):
            try:
                return func(*arg, **kwargs)
            except (requests.exceptions.RequestException, RetryableAPIError) as e:
                last_error = e
                logging.warning(f"Attempt {attempt} failed: {e}")
                if attempt < 3:
                    time.sleep(2 ** (attempt - 1))
        raise last_error
    return wrapper

messages = [
    {"role": "system", "content": "You are a helpful pharmacist assistant. Answer in 2-3 sentences."},
    {"role": "user", "content": "What is metformin used for?"},
    {"role": "assistant", "content": "Metformin is primarily used to help manage type 2 diabetes by lowering blood sugar and improving the body’s response to insulin. It may also be prescribed for other conditions, such as prediabetes or polycystic ovary syndrome (PCOS), depending on the situation."},
    {"role": "user", "content": "What are its common side effects?"}
]

@retry
def call_api(messages: list[dict]) -> tuple[str,str | None,dict,str]:
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {openai_key}",
        "Content-Type": "application/json",
    }
    body = {
        "model": "gpt-6-luna",
        "messages": messages,
        "max_completion_tokens": 200,
        "reasoning_effort": "low",
    }
    response = requests.post(url, headers = headers, json = body, timeout = 30)
    status_code = response.status_code
    if status_code in [429, 500, 502, 503, 504]:
        raise RetryableAPIError(f"OpenAI temporary error {status_code}: {response.text}")
    elif status_code != 200:
        raise ValueError(f"OpenAI error {status_code}: {response.text}")
    data = response.json()
    role = data["choices"][0]["message"]["role"]
    response_content = data["choices"][0]["message"]["content"]
    token_counts = data["usage"]
    finish_reason = data["choices"][0]["finish_reason"]
    return role, response_content, token_counts, finish_reason

try:
    role, response_content, token_counts, finish_reason = call_api(messages)
    logging.info(f"Calling Open AI api for the input: {messages}")
    print(f"role: {role}\n")
    print(f"content: {response_content}\n")
    print(f"Token counts: {token_counts}\n")
    print(f"finish reason: {finish_reason}\n")
except ValueError as e:
    logging.error(e)
except RetryableAPIError as e:
    logging.error(e)
except requests.exceptions.RequestException as e:
    logging.error(f"Could not reach openAI after 3 attempts: {e}")