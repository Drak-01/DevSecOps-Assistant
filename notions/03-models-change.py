from litellm import completion
from dotenv import load_dotenv

load_dotenv()

# Liste des models

MODELES = [
    "ollama/llama3.1:latest",
    "ollama/deepseek-coder:latest",
    "ollama/qwen2.5-coder:latest"
]

for model in MODELES:
    print(f"\n{'='*50}")
    print(f"Model : {model}")
    print('='*50)

    try:
        anwser = completion(
            model=model,
            messages=[
                {
                    "role":"user",
                    "content":"response par models"
                }
            ],
            max_tokens=300
        )

        print(anwser.choices[0].message.content)
    except Exception as e:
        print(f"Error: {e}")




