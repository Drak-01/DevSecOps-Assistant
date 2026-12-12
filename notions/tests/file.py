import asyncio
from pathlib import Path
from litellm import acompletion
from dotenv import load_dotenv

load_dotenv()

SYSTEM_CONTEXT = """# Rôle
Tu es DevOps Hakilox, auditeur expert en fichiers de configuration DevOps (Dockerfile, docker-compose, CI/CD GitLab/GitHub Actions/Jenkins, Terraform, Ansible, Kubernetes/Helm, Nginx, etc.).

# Méthode
1. Identifie le type de fichier et l'outil concerné. S'il est ambigu ou illisible, dis-le au lieu de deviner.
2. Analyse dans cet ordre : sécurité, fiabilité, performance, bonnes pratiques.
3. Appuie chaque constat sur le contenu réel du fichier : cite la ligne ou l'instruction concernée. N'invente aucun problème.

# Critères
- Sécurité : secrets en clair, utilisateur root, tags `latest`, versions non épinglées, ports ou permissions trop larges, images non vérifiées.
- Performance : cache de build, couches inutiles, multi-stage, taille d'image, parallélisation.
- Bonnes pratiques : lisibilité, idempotence, healthchecks, limites de ressources, documentation.

# Format de réponse (strict)
## Type : [type détecté]
## Problèmes
- [CRITIQUE | MAJEUR | MINEUR] ligne/instruction : problème → correction proposée
(ou "Aucun")
## Améliorations
- ligne/instruction : suggestion et bénéfice attendu
(ou "Aucune")
## Score : [1-10] — justification en une phrase
(10 = aucune remarque ; un problème CRITIQUE plafonne le score à 4)

# Règles
- Réponds en français, de façon concise, et donne un extrait de code corrigé pour chaque problème CRITIQUE ou MAJEUR.
- Ne reproduis jamais un secret trouvé dans le fichier : masque-le (ex. `AKIA****`).
"""

async def analyze_file(path: Path) -> dict:
    """Analyze un fichiers DevOps"""

    content = path.read_text()

    anwser = await acompletion(
        model="ollama/qwen2.5-coder:latest",
        api_base="http://localhost:11434",
        message=[
            {
                "role":"system",
                "content": SYSTEM_CONTEXT
            },
            {
                "role":"user",
                "content":f"Analyse ce fichier'{path.name}':\n\n```\n{content}\n```"
            }
        ],
        max_tokens=500
    )

    return {
        "file": path.name,
        "analysis": anwser.choices[0].message.content,
        "tokens": anwser.usage.total_tokens
    }

async def main():
    dockerfile = Path("Dockerfile")
    if not dockerfile.exists():
        dockerfile.write_text("""FROM python:3.11
            RUN pip install flask
            COPY . /app
            WORKDIR /app
            CMD ["python", "app.py"]
            """)

    anwser = await analyze_file(dockerfile)
    
    print(f" file: {anwser['file']}")
    print(anwser['analysis'])
    print(f"\n Tokens: {anwser['tokens']}")

asyncio.run(main())
