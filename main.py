from pagerank_module import run_pagerank
from transformer_module import get_text_embedding
from segmentation_module import segment_image
from clustering_module import run_kmeans

print("=== Hybrid AI System ===")

# PageRank
ranks = run_pagerank()
print("PageRank:", ranks)

# Transformer
embedding = get_text_embedding("AI improves search systems")
print("Text embedding length:", len(embedding))

# Image Segmentation
segment_image("sample.jpg")

# Clustering
run_kmeans()
