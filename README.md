# Hakilox DevOps

**Assistant en ligne de commande pour le DevOps et le DevSecOps, propulsé par un LLM open source exécuté en local.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![LiteLLM](https://img.shields.io/badge/LiteLLM-interface%20LLM-1F3A5F)
![Ollama](https://img.shields.io/badge/Ollama-LLM%20local-000000)
![Model](https://img.shields.io/badge/Mod%C3%A8le-Qwen2.5--Coder-6f42c1)
![Statut](https://img.shields.io/badge/statut-en%20d%C3%A9veloppement-orange)

> **Statut : projet personnel en cours de développement (première version).** Les fonctionnalités listées dans « Fonctionnalités » sont celles qui existent aujourd'hui ; ce qui est prévu figure dans la « Feuille de route ».

---

## Pourquoi ce projet ?

Les équipes DevOps et sécurité manipulent chaque jour des éléments sensibles : pipelines CI/CD, fichiers Docker, configurations d'infrastructure, journaux, extraits de code. Les coller dans un assistant hébergé par un tiers pose un problème de confidentialité.

**Hakilox DevOps** répond à ce besoin : un assistant spécialisé qui s'exécute **entièrement sur votre machine**. Le modèle tourne avec [Ollama](https://ollama.com), aucune donnée n'est envoyée à un service externe, et le tout fonctionne sans connexion Internet une fois le modèle téléchargé.

## Fonctionnalités

- **Exécution 100 % locale** : modèle open source servi par Ollama, aucun appel à une API cloud
- **Interface unifiée avec [LiteLLM](https://github.com/BerriAI/litellm)** : changer de modèle ou de fournisseur demande de modifier une seule ligne
- **Réponses en streaming** : le texte s'affiche au fil de la génération
- **Historique de conversation** : l'assistant garde le contexte des échanges de la session
- **Prompt système spécialisé** DevOps/DevSecOps : CI/CD, conteneurs, Infrastructure as Code, observabilité, sécurité
- **Génération déterministe** : température basse (0,2) pour des réponses techniques stables
- **Interface simple** : une boucle interactive dans le terminal, `quit`, `exit` ou `q` pour quitter

## Architecture

```mermaid
flowchart LR
    U[Utilisateur<br/>terminal] -->|question| A[Hakilox DevOps<br/>Python CLI]
    A -->|messages + historique| L[LiteLLM]
    L -->|API locale<br/>localhost:11434| O[Ollama]
    O --> M[(Qwen2.5-Coder<br/>modèle local)]
    M -->|tokens en streaming| O
    O --> L
    L -->|affichage progressif| U
```

Le flux reste sur la machine de l'utilisateur : le terminal, LiteLLM, Ollama et le modèle communiquent uniquement via `localhost`.

## Prérequis

| Élément | Détail |
|---|---|
| Python | 3.10 ou supérieur |
| Ollama | installé et lancé ([ollama.com/download](https://ollama.com/download)) |
| Modèle | `qwen2.5-coder` téléchargé via Ollama |
| Matériel | selon la taille du modèle choisi ; un processeur suffit pour les petits modèles, un GPU accélère nettement les réponses |

## Installation

```bash
# 1. Cloner le dépôt
git clone https://github.com/Drak-01/<nom-du-depot>.git
cd <nom-du-depot>

# 2. Créer un environnement virtuel
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Télécharger le modèle avec Ollama
ollama pull qwen2.5-coder
```

Vérifiez qu'Ollama est actif (il écoute par défaut sur `http://localhost:11434`) :

```bash
ollama list
```

## Utilisation

```bash
python main.py
```

Posez vos questions en langage naturel. Pour quitter : `quit`, `exit` ou `q`.

### Exemples de questions

- « Explique ce Dockerfile et indique les mauvaises pratiques de sécurité. »
- « Écris un pipeline GitHub Actions qui build une image Docker et la scanne avec Trivy. »
- « Quelle est la différence entre SAST, SCA et DAST, et où les placer dans un pipeline ? »
- « Comment éviter qu'un secret soit commité dans un dépôt Git ? »
- « Écris un module Terraform pour un bucket S3 privé avec chiffrement. »

## Configuration

Les paramètres actuels sont définis dans le code :

| Paramètre | Valeur | Rôle |
|---|---|---|
| `model` | `ollama_chat/qwen2.5-coder:latest` | Modèle utilisé, via le fournisseur Ollama de LiteLLM |
| `api_base` | `http://localhost:11434` | Adresse du serveur Ollama |
| `temperature` | `0.2` | Réponses plus cohérentes et moins aléatoires |
| `max_tokens` | `2048` | Longueur maximale d'une réponse |
| `stream` | `True` | Affichage progressif des réponses |

Pour utiliser un autre modèle local, téléchargez-le (`ollama pull <modele>`) puis remplacez le nom du modèle dans le code, par exemple `ollama_chat/<modele>`.

## Structure du projet

```
.
├── main.py             # Assistant en ligne de commande
├── requirements.txt    # Dépendances Python
└── README.md
```

## Sécurité et bonnes pratiques

- **Relisez toujours les commandes et les configurations générées** avant de les exécuter, surtout en production : un LLM peut produire une réponse plausible mais fausse ou dangereuse.
- L'exécution locale évite l'envoi de vos données à un tiers, mais **ne remplace pas** les bonnes pratiques de gestion des secrets : évitez de coller des mots de passe, clés d'API ou jetons dans vos questions.
- Les réponses dépendent du modèle choisi et de sa taille ; les modèles de petite taille se trompent plus souvent.

## Feuille de route

Fonctionnalités **prévues** (non implémentées à ce jour) :

- [ ] Configuration par variables d'environnement (`.env`) : modèle, adresse d'Ollama, température
- [ ] Gestion des erreurs : serveur Ollama arrêté, modèle absent, interruption propre (`Ctrl+C`)
- [ ] Limitation de la taille de l'historique pour respecter la fenêtre de contexte du modèle
- [ ] Commandes internes : `/reset` (vider l'historique), `/model` (changer de modèle)
- [ ] Analyse de fichiers : revue d'un `Dockerfile`, d'un pipeline CI ou d'un fichier Terraform passé en argument
- [ ] Explication d'alertes de sécurité (journaux Wazuh, alertes SIEM) et recommandation d'actions, à partir d'exemples simulés
- [ ] Image Docker et tests automatisés
- [ ] Intégration continue du dépôt (lint, tests, analyse de dépendances)

## Technologies

- **Python** : langage du projet
- **LiteLLM** : couche d'abstraction pour interroger différents LLM avec une même interface
- **Ollama** : exécution locale de modèles open source
- **Qwen2.5-Coder** : modèle orienté code et tâches techniques

## Auteur

**Keita Badra Aliou** : étudiant ingénieur en cybersécurité (ENSIASD)

- Site : [hakilox.com](https://hakilox.com)
- GitHub : [@Drak-01](https://github.com/Drak-01)

## Licence

Distribué sous licence MIT.# DevSecOps-Assistant
