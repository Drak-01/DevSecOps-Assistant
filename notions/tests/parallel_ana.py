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

async def analyze_file(path_file:Path)  -> dict:
    start = time.time()

    content = path_file.read_text()

    anwser = await acompletion(
        model="ollama/qwen2.5-coder:latest",
        api_base="http://localhost:11434",
        messages=[
            {"role": "system", "content": SYSTEM_CONTEXT},
            {"role": "user", "content": f"Fichier: {path_file.name}\n\n```\n{content}\n```"}
        ],
        max_tokens=300
    )
    
    during = time.time() - start

    return {
        "file": path_file.name,
        "time": during,
        "analysis": anwser.choices[0].message.content,
        "tokens": anwser.usage.total_tokens
    }

PATTERNS = [
    "Dockerfile",
    "docker-compose*.yml",
    "docker-compose*.yaml",
    "docker-compose*.*.yaml",
    ".gitlab-ci.yml",
    ".github/workflows/*.yml",
    "Jenkinsfile",
]
IGNORED = {"node_modules", ".venv", ".git"}

async def analyze_projet(directory: Path) -> list[dict]:
    files = set()
    for pattern in PATTERNS:
        for f in directory.rglob(pattern):
            if f.is_file() and not IGNORED & set(f.relative_to(directory).parts):
                files.add(f)
    files = sorted(files)

    if not files:
        print("Aucun fichier trouvé")
        return []

    print(f"Analyse sur {len(files)} fichiers....")
    return await asyncio.gather(*[analyze_file(f) for f in files])


async def main():
    test_dir = Path("./portfolio")

    docker_file = Path("./portfolio/Dockerfile")

    start = time.time()

    answer = await analyze_projet(test_dir)

    during = time.time() - start

    for r in answer:
        print(f"{'='*50}")
        print(f"files {r['file']} [{r['time']:.1f}s]")
        print(f"{'='*50}")
        print(r['analysis'])
        print()
    
    # Résumé
    print(f"\n{'='*50}")
    print(f"📊 RÉSUMÉ")
    print(f"{'='*50}")
    print(f"Fichiers analysés: {len(answer)}")
    print(f"Temps total: {during:.2f}s")
    sum_individual = sum(r['time'] for r in answer)
    print(f"Temps si séquentiel: ~{sum_individual:.2f}s")
    print(f"Gain: {sum_individual/during:.1f}x plus rapide")

asyncio.run(main())



