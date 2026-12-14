from litellm import embedding
from dotenv import load_dotenv

load_dotenv()

answer = embedding(
    model="ollama/nomic-embed-text",
    api_base="http://localhost:11434",
    input=["Comment configurer un pipeline GitLab CI ?"]
)

vector = answer.data[0]["embedding"]

print(f"Dimensions: {len(vector)}")  # 1536
print(f"Échantillon: {vector[:5]}")

Maintenant, réécrire mon CV en master template. Il faut respecter le formule de Google XY Z qui peut reculer le recruteur à moins de 10 secondes. Supprimer toutes les mots inutiles Qui peut faire recruter les recruteurs en moins de 10 secondes. Ce CV doit être un master template. Je ne veux pas d'un CV ordinaire, mais d'un CV qui sort du lot. Avec la capacité de le réadapter à n'importe quelle offre en fonction de mon profil.