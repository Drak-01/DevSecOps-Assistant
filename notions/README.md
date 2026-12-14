# Journal d'apprentissage : de l'appel LLM au RAG DevSecOps

Ce dossier est mon **laboratoire**. Chaque script isole **une seule notion**, apprise et testée avant d'être intégrée à l'assistant ([`../main.py`](../main.py)). Il montre ma progression réelle, étape par étape.

> Les scripts sont des exercices : volontairement courts, parfois inachevés. Le code qui sert vraiment se trouve dans `main.py`.

## Parcours

```mermaid
flowchart LR
    A[1. Bases LLM<br/>streaming, historique] --> B[2. Multi-modèles<br/>LiteLLM]
    B --> C[3. Async<br/>audit parallèle]
    C --> D[4. Embeddings<br/>similarité cosinus]
    D --> E[5. Base de<br/>connaissances]
    E --> F[6. RAG intégré<br/>à l'assistant]
    style E stroke-dasharray: 5 5
    style F stroke-dasharray: 5 5
```

### Étape 1 : bases d'un assistant LLM

| Script | Notion | Ce que j'en retiens |
|---|---|---|
| [`00-stream.py`](00-stream.py) | Streaming | Afficher les tokens au fil de l'eau (`stream=True`) au lieu d'attendre la réponse complète |
| [`01-history.py`](01-history.py) | Mémoire de conversation | Un LLM est sans état : c'est la liste `messages` (system / user / assistant) qui porte le contexte |

### Étape 2 : changer de modèle sans réécrire le code

| Script | Notion | Ce que j'en retiens |
|---|---|---|
| [`03-models-change.py`](03-models-change.py) | Abstraction LiteLLM | Comparer Llama 3.1, DeepSeek-Coder et Qwen2.5-Coder sur le même prompt ; le fournisseur se change en une ligne |

### Étape 3 : asynchronisme et audit de fichiers ([`tests/`](tests/))

| Script | Notion | Ce que j'en retiens |
|---|---|---|
| [`test_asyncio_basics.py`](tests/test_asyncio_basics.py) | `acompletion` | Premier appel asynchrone au LLM |
| [`file.py`](tests/file.py) | Audit d'un fichier | Prompt d'auditeur : gravité `CRITIQUE / MAJEUR / MINEUR`, score sur 10, secrets masqués |
| [`parallel_ana.py`](tests/parallel_ana.py) | `asyncio.gather` | Découvrir tous les fichiers DevOps d'un projet, les analyser en parallèle et mesurer le gain par rapport au séquentiel |
| [`rate_limited.py`](tests/rate_limited.py) | `asyncio.Semaphore` | Limiter à 5 le nombre d'appels simultanés pour ne pas saturer le modèle |
| [`error.py`](tests/error.py) | Robustesse | Retries avec backoff exponentiel et gestion des erreurs de connexion ou de quota |
| [`portfolio/`](tests/portfolio/) | Jeu de test | Un vrai `Dockerfile` multi-stage et un `docker-compose` durci (non-root, `read_only`, `cap_drop: ALL`, limites de ressources) à auditer |

### Étape 4 : embeddings et recherche sémantique ([`RAG/`](RAG/))

| Script | Notion | Ce que j'en retiens |
|---|---|---|
| [`01-embedding_basic.py`](RAG/01-embedding_basic.py) | Embedding | Transformer un texte en vecteur avec `nomic-embed-text` (exécuté en local) |
| [`02-similarity.py`](RAG/02-similarity.py) | Similarité cosinus | Classer des documents DevOps selon leur proximité de sens avec une question |

### Étape 5 : base de connaissances 🚧 *en cours*

| Script | Notion | Objectif |
|---|---|---|
| [`03-knowledge_base.py`](RAG/03-knowledge_base.py) | Index sémantique | Ajouter des documents, rechercher les top-k plus pertinents, sauvegarder et recharger l'index en JSON |

### Étape 6 : RAG intégré à l'assistant ⏳ *à venir*

Injecter les documents retrouvés dans le prompt de `main.py` pour obtenir des réponses **sourcées**, puis passer à une base vectorielle (ChromaDB ou FAISS) et découper les documents en morceaux (chunking).

## Notes théoriques

[`Notions.md`](Notions.md) rassemble les concepts derrière le code : mécanisme d'attention (Query / Key / Value), embeddings et similarité cosinus.

## Lancer un exercice

Ollama doit tourner sur `localhost:11434`, avec les modèles `qwen2.5-coder` et `nomic-embed-text` téléchargés.

```bash
python notions/00-stream.py
python notions/RAG/02-similarity.py

# parallel_ana.py cherche ./portfolio : il se lance depuis notions/tests
cd notions/tests && python parallel_ana.py
```
