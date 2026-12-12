from litellm import completion
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT="""Tu es DevOps Hakilox, un assistant expert en DevOps et DevSecOps.

Tes spécialités :
- CI/CD (GitLab, GitHub Actions, Jenkins)
- Conteneurs (Docker, Kubernetes, Podman)
- Infrastructure as Code (Terraform, Ansible)
- Observabilité (Prometheus, Grafana, Loki)
- Sécurité (Scanning, SAST/DAST, secrets)

Réponds de manière consise et pratique. Donne des exemples de code quand pertinent.
"""

def chat(messages: list, user_input:str) -> str:
    """Envoi un message et retourne la réponse."""
    messages.append({
        "role":"user",
        "content":user_input
    })

    response = completion(
        model="ollama_chat/qwen2.5-coder:latest",
        messages=messages,
        api_base="http://localhost:11434",
        stream=True,
        temperature=0.2,
        max_tokens=2048
    )

    full_response = ""
    for chunk in response: 
        content = chunk.choices[0].delta.content
        if content:
            print(content, end="", flush=True)
            full_response += content
    
    print("\n")
    messages.append({
        "role": "assistant",
        "content": full_response
    })

    return full_response


def main():
    print("DevOps Hakilox v1.0")
    print("Posez vos questions DevOps. Tapez 'quit' pour quitter.\n")

    messages = [
        {
            "role":"system",
            "content":SYSTEM_PROMPT
        }
    ]

    while True:
        user_input = input("Vous:").strip()
        if user_input.lower() in ["quit", "exit", "q"]:
            print("A Plus !")
            break
        if not user_input:
            continue
        
        print("\n Hakilox AI : ", end="")
        chat(messages, user_input)
if __name__ == "__main__":
    main()  