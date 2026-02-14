from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from openai import OpenAI

# 1. Load the AI Model
print("Loading AI model... please wait.")
model = SentenceTransformer('all-MiniLM-L6-v2')

# 2. Your Product List (The "Data" part)
products = [
    "Red running shoes for marathons",
    "Cotton blue summer dress",
    "Waterproof hiking boots",
    "Formal black leather shoes",
    "Green cricket jersey"
]

# 3. Create Embeddings
product_embeddings = model.encode(products)

def search(user_query):
    query_embedding = model.encode([user_query])
    # Math to find the best match
    similarities = cosine_similarity(query_embedding, product_embeddings)
    best_index = np.argmax(similarities)
    return products[best_index]

# 4. Run a test
query = "I need something for a wedding"
result = search(query)
print(f"\nUser asked: '{query}'")
print(f"AI Recommended: '{result}'")