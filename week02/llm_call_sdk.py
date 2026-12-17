import openai
from openai import OpenAI
from dotenv import load_dotenv
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    filename="week02/api_call_sdk.log"
)

load_dotenv()
client = OpenAI(api_key="wrong-key")

model = "gpt-6-luna"
messages = [
    {"role": "system", "content": "You are a helpful pharmacist assistant. Answer in 2-3 sentences."},
    {"role": "user", "content": "What is metformin used for?"},
    {"role": "assistant", "content": "Metformin is primarily used to help manage type 2 diabetes by lowering blood sugar and improving the body’s response to insulin. It may also be prescribed for other conditions, such as prediabetes or polycystic ovary syndrome (PCOS), depending on the situation."},
    {"role": "user", "content": "What are its common side effects?"}
]

try:
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        max_completion_tokens=200,
        reasoning_effort= "none"
    )
    print(response.choices[0].message.content)
    print(response.usage)
except openai.AuthenticationError as e:
    logging.error(f"Authentication failed (401): check OPENAI_API_KEY in .env. Details: {e.message}")

except openai.BadRequestError as e:
    logging.error(f"Bad request (400): fix the request body. Details: {e.message}")

except openai.NotFoundError as e:
    logging.error(f"Not found (404): check the model name. Details: {e.message}")

except openai.RateLimitError as e:
    logging.error(f"Rate limit or out of credit (429), still failing after the SDK's retries. Details: {e.message}")

except openai.APIConnectionError as e:
    logging.error(f"Could not reach OpenAI (network problem or timeout): {e}")

except openai.APIStatusError as e:
    logging.error(f"OpenAI returned an error ({e.status_code}): {e.message}")

except openai.APIError as e:
    logging.error(f"Unexpected OpenAI error: {e}")