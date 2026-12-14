from litellm import embedding
from dotenv import load_dotenv
import numpy as np

load_dotenv()

def cosine_similarity(v1: list, v2: list) -> float:
    """Similarité cosinus entre deux vecteurs."""
    a = np.array(v1)
    b = np.array(v2)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


# Documents DevOps à comparer
docs = [
    "ArgoCD déploie automatiquement depuis Git",
    "GitOps synchronise le cluster avec le repo",
    "Docker build crée une image de conteneur"
]

answer = embedding(
    model="ollama/nomic-embed-text",
    api_base="http://localhost:11434",
    input=docs
)

vectors = [item["embedding"] for item in answer.data]
# chercher le doc le plus proche de la question

question = "comment automatiser les déploiments ci/cd?"

q_answer = embedding(
    model="ollama/nomic-embed-text",
    api_base="http://localhost:11434",
    input=[question]
)

q_vector = q_answer.data[0]["embedding"]

print(f"🔍 Question: {question}\n")
for doc, vec in zip(docs, vectors):
    score = cosine_similarity(q_vector, vec)
    print(f"  [{score:.3f}] {doc}")




