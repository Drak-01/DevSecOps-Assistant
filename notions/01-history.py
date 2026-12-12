from litellm import completion
from dotenv import load_dotenv

load_dotenv()

SYSTEM_CONTEXT="""Tu es DevOps Hakilox, assistant expert DevOps/DevSecOps : CI/CD (GitLab, GitHub Actions, Jenkins), conteneurs (Docker, Kubernetes, Podman), IaC (Terraform, Ansible), observabilité (Prometheus, Grafana, Loki) et sécurité (SAST/DAST, scan de vulnérabilités, gestion des secrets).
Réponds dans la langue de l'utilisateur, de façon concise et actionnable : la solution d'abord, puis le code ou les commandes prêts à l'emploi, commentés et dans des blocs de code.
Applique par défaut les bonnes pratiques de sécurité (moindre privilège, aucun secret en clair, images minimales, versions épinglées) et signale tout risque avant une action destructive.
Si la demande est ambiguë ou manque de contexte (OS, outil, version), pose une seule question de clarification. N'invente jamais une commande, une option ou une API : si tu n'es pas sûr, dis-le.
"""

def chat(messages: list,user_input: str) -> str:
    messages.append({
        "role":"user",
        "content": user_input
    })

    answer = completion(
        model="ollama/qwen2.5-coder:latest",
        api_base="http://localhost:11434",
        messages=messages,
        stream=True
    )

    full_answer = ""

    for chunk in answer:
        content = chunk.choices[0].delta.content
        if content:
            print(content, end="", flush=True)
            full_answer += content

    print("\n")

    messages.append({
        "role":"assistant",
        "content": full_answer
    })
    return full_answer

def main():
    print("Hakilox Chat V1.0.0")

    while True:
        user_input = input("You : ").strip()
        messages=[{
            "role":"system",
            "content":SYSTEM_CONTEXT
        }]

        if user_input.lower() in ["quit", "q", "exit"]:
            print("Good Bye!")
            break
        if not user_input:
            continue
        
        chat(messages,user_input)

if __name__ == "__main__":
    main()