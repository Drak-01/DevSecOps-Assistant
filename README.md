# DevSecOps Assistant: un RAG 100 % local pour auditer l'infrastructure

**Un assistant IA qui relit vos Dockerfile, pipelines CI/CD et fichiers d'infrastructure, et qui répond à vos questions DevSecOps sans qu'aucune ligne de code ne quitte votre machine.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![LiteLLM](https://img.shields.io/badge/LiteLLM-abstraction%20LLM-1F3A5F)
![Ollama](https://img.shields.io/badge/Ollama-LLM%20local-000000)
![RAG](https://img.shields.io/badge/RAG-embeddings%20%2B%20cosinus-0A7E8C)
![asyncio](https://img.shields.io/badge/asyncio-analyse%20parall%C3%A8le-4B8BBE)
![Statut](https://img.shields.io/badge/statut-construit%20en%20public-orange)

> **Construit en public.** J'apprends l'IA appliquée à la sécurité en construisant ce projet étape par étape. Chaque notion apprise est codée dans [`notions/`](notions/), puis intégrée à l'assistant ([`main.py`](main.py)).

---

## En bref (ce qui est déjà réalisé)

| Réalisation | Résultat | Comment |
|---|---|---|
| **Assistant DevSecOps en CLI, opérationnel** | Aucune donnée envoyée à un service cloud | LLM open source (Qwen2.5-Coder) servi par Ollama, appelé via LiteLLM, avec streaming et historique de conversation |
| **Auditeur de fichiers d'infrastructure** | Rapport structuré par fichier : gravité `CRITIQUE / MAJEUR / MINEUR` et score sur 10 | Prompt système d'audit (sécurité → fiabilité → performance), qui masque les secrets détectés |
| **Analyse de plusieurs fichiers en parallèle** | Temps total comparé au temps séquentiel, mesuré par le script | `asyncio.gather` + découverte automatique des `Dockerfile`, `docker-compose`, `.gitlab-ci.yml`, workflows GitHub, `Jenkinsfile` |
| **Charge maîtrisée sur le LLM** | 5 appels simultanés au maximum, quel que soit le nombre de fichiers | `asyncio.Semaphore` |
| **Comparaison de modèles** | 3 modèles locaux testés sur le même prompt (Llama 3.1, DeepSeek-Coder, Qwen2.5-Coder) | Changement de modèle en une ligne grâce à LiteLLM |
| **Premières briques RAG** | Recherche sémantique sur des documents DevOps | Embeddings `nomic-embed-text` + similarité cosinus (NumPy) |

## Pourquoi ce projet ?

Les équipes DevOps et sécurité manipulent chaque jour des éléments sensibles : pipelines, configurations d'infrastructure, journaux, secrets. Les coller dans un assistant hébergé par un tiers est un risque de fuite.

L'objectif : **un assistant DevSecOps qui tourne entièrement en local** et qui s'appuie sur une **base de connaissances** (bonnes pratiques, CIS Benchmarks, OWASP, documentation interne) grâce au RAG, pour donner des réponses sourcées plutôt qu'inventées.

## Architecture cible

```mermaid
flowchart LR
    U[Utilisateur<br/>CLI] -->|question ou fichier| A[DevSecOps Assistant]
    A -->|1. embedding de la question| E[nomic-embed-text]
    E --> K[(Base de connaissances<br/>vecteurs + documents)]
    K -->|2. top-k documents pertinents| A
    A -->|3. question + contexte| L[LiteLLM]
    L --> O[Ollama<br/>Qwen2.5-Coder]
    O -->|réponse en streaming| U
```

Tout communique via `localhost` : aucune requête ne sort de la machine.

| Brique | État |
|---|---|
| CLI, streaming, historique (`main.py`) | ✅ Fonctionnel |
| Audit de fichiers, analyse parallèle, limitation de débit | ✅ Prototypé dans `notions/tests/` |
| Embeddings et similarité cosinus | ✅ Prototypé dans `notions/RAG/` |
| Base de connaissances (indexation, recherche top-k, sauvegarde JSON) | 🚧 En cours (`notions/RAG/03-knowledge_base.py`) |
| Injection du contexte RAG dans l'assistant | ⏳ Prévu |

## Démarrage rapide

**Prérequis :** Python 3.10+, [Ollama](https://ollama.com/download) installé et lancé.

```bash
git clone https://github.com/Drak-01/DevSecOps-Assistant.git
cd DevSecOps-Assistant

python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pip install numpy                 # requis par les scripts notions/RAG

ollama pull qwen2.5-coder         # modèle de chat
ollama pull nomic-embed-text      # modèle d'embeddings (RAG)

python main.py                    # lancer l'assistant ; quit / exit / q pour quitter
```

**Exemples de questions :**

- « Explique ce Dockerfile et indique les mauvaises pratiques de sécurité. »
- « Écris un pipeline GitHub Actions qui build une image et la scanne avec Trivy. »
- « Quelle différence entre SAST, SCA et DAST, et où les placer dans un pipeline ? »

## Structure du dépôt

```
.
├── main.py                     # Assistant DevSecOps (CLI) : le produit
├── requirements.txt
└── notions/                    # Journal d'apprentissage : une notion = un script
    ├── README.md               # Parcours détaillé et compétences acquises
    ├── Notions.md              # Notes théoriques (attention, embeddings, cosinus)
    ├── 00-stream.py            # Streaming des réponses
    ├── 01-history.py           # Mémoire de conversation
    ├── 03-models-change.py     # Comparaison de modèles locaux
    ├── tests/                  # Async, audit de fichiers, parallélisme, erreurs
    │   └── portfolio/          # Fichiers Docker réels servant de jeu de test
    └── RAG/                    # Embeddings → similarité → base de connaissances
```

**Le principe :** `notions/` sert de laboratoire et `main.py` de produit. Une compétence est d'abord isolée et testée dans un petit script, puis intégrée à l'assistant une fois maîtrisée. Le détail du parcours est dans [notions/README.md](notions/README.md).

## Feuille de route

- [x] Assistant CLI local : streaming, historique, prompt système DevSecOps
- [x] Audit de fichiers DevOps avec rapport structuré et score
- [x] Analyse parallèle et limitation de débit (`asyncio`)
- [x] Embeddings et recherche par similarité cosinus
- [ ] Base de connaissances persistante (indexation, top-k, sauvegarde)
- [ ] Pipeline RAG complet : découpage des documents, base vectorielle (ChromaDB/FAISS), réponses citant leurs sources
- [ ] Commande `review <fichier>` dans l'assistant, branchée sur l'auditeur
- [ ] Explication d'alertes de sécurité (Wazuh, SIEM) avec recommandations
- [ ] Configuration par `.env`, gestion des erreurs, tests automatisés
- [ ] CI du dépôt : lint, tests, scan des dépendances et des secrets (Trivy, Gitleaks)

## Sécurité

- Relisez toujours les commandes et configurations générées avant de les exécuter : un LLM peut produire une réponse plausible mais fausse.
- L'exécution locale ne remplace pas une bonne gestion des secrets : ne collez pas de mots de passe ni de jetons dans vos questions.

## Auteur

**Keita Badra Aliou**, étudiant ingénieur en cybersécurité (ENSIASD). Je m'intéresse au **DevSecOps** et à l'**IA appliquée à la sécurité** : sécuriser les pipelines, durcir les conteneurs, automatiser l'audit.

📫 **Ouvert aux stages, alternances et collaborations** en DevSecOps, sécurité cloud ou IA appliquée à la sécurité. Écrivez-moi via mon site.

- Site : [hakilox.com](https://hakilox.com)
- GitHub : [@Drak-01](https://github.com/Drak-01)

## Licence

MIT
