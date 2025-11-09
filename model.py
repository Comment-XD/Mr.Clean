from bertopic import BERTopic
from preprocess import extract_transform_load_pipeline
from langchain_ollama import ChatOllama, OllamaEmbeddings
import os

"""
Clustering Algorithm To Recognize Text Similarity

Large Corpus of Data -> Encoder -> High Semantic Word Embeddings, 


Group documents into clusters and measure their
Silhouette Score	How close samples are to their own cluster vs. others.	(b - a) / max(a, b)
Davies–Bouldin Index (DBI)	Average similarity between clusters (lower is better).	Intra/inter variance ratio
Calinski–Harabasz Index	Ratio of between-cluster dispersion to within-cluster dispersion.	Higher = better separation
Topic Coherence (C_v, NPMI)	For topic/word clusters — measures semantic coherence between top words.

For Evaluating Cluster Label Quality
# Compare Cosine Similarity between Centroid Embedding and Label Embedding

"""

if __name__ == "__main__":
    downloads_path = os.path.join(os.path.expanduser("~"), "Downloads")
    db = extract_transform_load_pipeline(downloads_path)    
    
    docx_contents = [doc.metadata["name"] + doc.page_content for doc in db]
    topic_model = BERTopic()
    
    topics, probs = topic_model.fit_transform(docx_contents)
    print(topic_model.get_document_info(docx_contents))
    print(topic_model.get_topic_info())
