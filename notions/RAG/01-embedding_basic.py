from litellm import embedding
from dotenv import load_dotenv

load_dotenv()

answer = embedding(
    model="ollama/nomic-embed-text",
    api_base="http://localhost:11434",
    input=["Comment configurer un pipeline GitLab CI ?"]
)

vector = answer.data[0]["embedding"]

print(f"📐 Dimensions: {len(vector)}")  # 1536
print(f"📊 Échantillon: {vector[:5]}")

