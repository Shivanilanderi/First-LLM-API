
import ollama

# Send a prompt to the local LLM
response = ollama.chat(
    model="llama3.2",

    messages=[
        {
            "role": "user",
            "content": "Explain what a Large Language Model is in 3 simple sentences."
        }
    ]
)

# Extract the model's response
answer = response.message.content

# Display the response
print("LLM Response:")
print(answer)
