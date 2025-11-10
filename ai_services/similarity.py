# ai_services/similarity.py
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

def check_similarity(new_synopsis, existing_synopses):
    new_embedding = model.encode(new_synopsis, convert_to_tensor=True)
    scores = [util.cos_sim(new_embedding, model.encode(text, convert_to_tensor=True)).item() for text in existing_synopses]
    return max(scores)
