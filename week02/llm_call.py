from dotenv import load_dotenv
import os
import json
import requests
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    filename="week02/api_call_retry.log"
)

load_dotenv()

openai_key = os.getenv("OPENAI_API_KEY") 

def retry(func):
    def wrapper(*arg, **kwargs):
        last_error = None
        for attempt in range(1,4):
            try:
                return func(*arg, **kwargs)
            except requests.exceptions.RequestException as e:
                last_error = e
                logging.warning(f"Attempt {attempt} failed: {e}")
        raise last_error
    return wrapper

@retry
def call_api(content):
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {openai_key}",
        "Content-Type": "application/json",
    }
    body = {
        "model": "gpt-5.4-nano",
        "messages": [
            {
                "role": "system",
                "content": "You are a Senior AI Engineer. Answer in 2-3 sentences"
            },
            {
                "role": "user",
                "content": content
            },
        ]
    }
    response = requests.post(url, headers = headers, json = body, timeout = 30)
    status_code = response.status_code
    if status_code != 200:
        raise ValueError(f"OpenAI error {status_code}: {response.text}")
    data = response.json()
    role = data["choices"][0]["message"]["role"]
    response_content = data["choices"][0]["message"]["content"]
    return role, response_content

content = "Help me prepare for AI Engineer interview."
try:
    role, response_content = call_api(content)
    logging.info(f"Calling Open AI api for the input: {content}")
    print(f"role: {role}")
    print(f"content: {response_content}")
except ValueError as e:
    logging.error(e)
except requests.exceptions.RequestException as e:
    logging.error(f"Could not reach openAI after 3 attempts: {e}")