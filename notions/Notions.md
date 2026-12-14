# LLM & RAG

Mécanisme d'attention et relations contextuelles dans les transformers
Le mécanisme d'attention est l'innovation clé des LLM modernes. Il permet au modèle de peser l'importance de chaque mot dans une phrase pour en comprendre le contexte. Par exemple, dans "Le chat que j'ai adopté hier mange ses croquettes", l'attention aide le modèle à comprendre que "ses" se réfère au "chat".

Techniquement, l'attention calcule des scores de pertinence entre les mots. Pour chaque mot, le modèle évalue à quel point les mots qu'il peut regarder sont importants pour définir son sens dans ce contexte précis.

Query, Key et Value : les trois vecteurs de chaque token
Pour calculer ces scores, le modèle ne compare pas directement les tokens. À partir du vecteur de chaque token (la suite de nombres que lui donne la couche d'embedding), il produit trois nouveaux vecteurs, chacun avec un rôle précis :

la Query (Q) exprime ce que ce token cherche chez les autres tokens ;
la Key (K) décrit ce que ce token offre, pour qu'on puisse le comparer à une Query ;
la Value (V) contient l'information que ce token transmet quand on s'intéresse à lui.


## LiteLLM Async : analyse DevOps en parallèle

Lui apprendre à analyse plusieurs fichier en parallèle.

- `completion` : 
- `acompletion`: 
- `asyncio.gathe()`:



## Embeddings

Un embedding est une représentation d'un texte (ou d'une image, d'un son) sous forme d'une liste de nombres, un vecteur, qui encode son sens : deux contenus de sens proche ont des vecteurs proches.

## cosinus
La similarité mesure à quel point deux éléments se ressemblent. Pour des embeddings, on utilise la similarité cosinus : le cosinus de l'angle entre les deux vecteurs.

```bash
cos(a, b) = (a · b) / (‖a‖ × ‖b‖)
```