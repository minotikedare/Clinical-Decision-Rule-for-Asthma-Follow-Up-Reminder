from pathlib import Path
import ollama

# Define file paths
data_dir = Path(__file__).parent / "data"
system_prompt_path = data_dir / "system_prompt.md"
user_prompt_path = data_dir / "user_prompt.md"
response_path = data_dir / "cdr_response.md"

# Load prompts
with open(system_prompt_path) as f:
    system_prompt = f.read()

with open(user_prompt_path) as f:
    user_prompt = f.read()

# Call the LLM
response = ollama.chat(
    model="llama3",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]
)

# Save the response
with open(response_path, "w") as f:
    f.write(response["message"]["content"])

print("CDR response saved to:", response_path)


