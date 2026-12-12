import asyncio, time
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

# Maximum 5 appels API simultanés
RATE_LIMITED=5
semaphore = asyncio.Semaphore(RATE_LIMITED)

async def analyze_with_rate_limit(filepath: Path, system_context: str) -> list[dict]:
    
    async with semaphore:
        content = filepath.read_text()

        anwser = await acompletion(
            model="ollama/qwen2.5-coder:latest",
            api_base="http://localhost:11434",
            messages=[
                {"role": "system", "content": system_context},
                {"role": "user", "content": f"Fichier: {filepath.name}\n\n```\n{content}\n```"}
            ],
            max_tokens=300
        )

        return {
            "file": filepath.name,
            "anwser": anwser.choices[0].message.content
        }

async def analyze_many(files: list[Path]) -> list[dict]:
    system_context = SYSTEM_CONTEXT

    tasks = [analyze_with_rate_limit(f,system_context) for f in files]
    results = await asyncio.gather(*tasks)
    return results

async def main():
     # Simule 15 fichiers à analyser
    files = [Path(f"config_{i}.yml") for i in range(15)]
    for f in files:
        f.write_text(f"# Config {f.name}\nkey: value")

    print(f"🔍 Analyse de {len(files)} fichiers (max {RATE_LIMITED} simultanés)...")
    results = await analyze_many(files)
    print(f"✅ {len(results)} fichiers analysés") 

    for f in files:
        f.unlink()

asyncio.run(main())
