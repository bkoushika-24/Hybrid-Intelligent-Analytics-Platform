from transformers import pipeline

def get_text_embedding(text):
    nlp = pipeline("feature-extraction")
    return nlp(text)
