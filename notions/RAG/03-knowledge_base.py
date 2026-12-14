from litellm import acompletion, embedding
from pathlib import Path
import json
import numpy as np
from dotenv import load_dotenv


load_dotenv()

def cosine_similarity(v1: list, v2:list)-> float:
    a = np.array(v1)
    b np.array(v2)
    return np.dot(a,b)/ (np.linalg.norm(a) * np.linalg.norm(b))

class knowledgeBase:
    """Base de connaissances DevOps avec recherche sémantique"""

    def __init__(self, model: str = "ollama/nomic-embed-text", api_base="http://localhost:11434"):
        self.model = model
        self.api_base = api_base
        self.documents : list[dist] = []
        self.vectors: list[fload] = []

    def add_document(self, title: str, content: str, tags: list[str] = none):
        """AJOUTE un document à la base"""
        text = f"{title}\n\n{content}"

        # Générer embedding
        answer_emb = embedding(model=self.model,api_base=self.api_base, input=[text])
        vector = answer_emb.data[0]["embedding"]

        self.documents.append({
            "title": title,
            "content": content,
            "tags": tags or []
        })
        self.vectors.append(vector)

    def search(self, query: str, top_k: int = 3) -> list[dist]:
        """Recherche les documents les plus pertinents."""

        # embedding la requete
        answer_emb = embedding(
            model=self.model,
            api_base=self.api_base,
            input=[query]
        )

        query_vector = answer_emb.data[0]["embedding"]

        # Calculer score
        scored = []
        for doc, vec in zip(self.documents, self.vectors)
            score = cosine_similarity(query_vector,vec)
            scored.append({"score": score, **doc})
        
        return sorted(scored, key=lambda x: x["score"], reverse=True)[:top_k]

    def save(self, path: str):
        """Sauvegarde l'index sur disque."""
        data = {
            "documents": self.documents,
            "vectors": self.vectors
        }
        Path(path).write_text(json.dumps(data))   

    def load(self, path: str):
        """Charge l'index depuis le disque."""
        data = json.loads(Path(path).read_text())
        self.documents = data["documents"]
        self.vectors = data["vectors"]

