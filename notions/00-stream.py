from litellm import completion
from dotenv import load_dotenv

load_dotenv()

full_answer = ""
answer = completion(
    model="ollama/qwen2.5-coder:latest",
    api_base="http://localhost:11434",
    temperature=0.2,
    messages=[{
        "role":"user",
        "content":"Liste 5 outils essentiels en DevSecOps."
    }],
    stream=True
)

for chunk in answer:
    content = chunk.choices[0].delta.content or ""
    print(content, end="", flush=True)
    full_answer += content

print()