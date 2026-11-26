
import os
from dotenv import load_dotenv
from openai import OpenAI

# Step 1: Load environment variables from .env
load_dotenv()

# Step 2: Get API key
api_key = os.getenv("OPENAI_API_KEY")

# Step 3: Check whether API key exists
if not api_key:
    raise ValueError("OPENAI_API_KEY not found. Please check your .env file.")

# Step 4: Initialize OpenAI client
client = OpenAI(api_key=api_key)

# Step 5: Send a prompt to the LLM
response = client.responses.create(
    model="gpt-5.5",
    input="Explain what a Large Language Model is in 3 simple sentences."
)

# Step 6: Print the response
print("\nLLM Response:")
print(response.output_text)
