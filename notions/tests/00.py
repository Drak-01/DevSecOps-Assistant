from litellm import completion
from dotenv import load_dotenv

load_dotenv()

# First Q
response=completion(
    model="gpt-4.1-mini",
    message=[
        {
            "role":"user",
            "content":"Explique la différence entre Docker et une VM en 3 lignes"
        },
        stream=true
    ]
)

for chunk in response:
    content = chunk.choices[0].delta.content or ""
    print(content, end="", flush=true)

print()