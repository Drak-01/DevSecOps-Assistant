from litellm import completion
from dotenv import load_dotenv

load_dotenv()

QUESTION = "Donne 3 bonnes pratiques pour écrire un Dockerfile"

MODELES = [
    "ollama/qwen2.5-coder:latest",
    "ollama/deepseek-coder:latest",
]


for model in MODELES:
    print(f"\n{'='*50}")
    print(f"Réponse de {modele}")
    print('='*50)

    try:
        response = [
            model=model,
            messages=[
                "role":"user",
                "content": QUESTION
            ],
            max_tokens=300
        ]

        print(response.choices[0].message.content)
    except Exception as e:
        print(f"Erreur: {e}")
