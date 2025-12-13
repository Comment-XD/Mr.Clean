from bertopic import BERTopic
from preprocess import extract_transform_load_pipeline
from sklearn.feature_extraction.text import CountVectorizer
from sentence_transformers import SentenceTransformer
import warnings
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
    warnings.filterwarnings("ignore")
    downloads_path = os.path.join(os.path.expanduser("~"), "Documents")
    db = extract_transform_load_pipeline(downloads_path, summarize=True)  
    
    embedding_model = SentenceTransformer("all-mpnet-base-v2")
    
    # Removes the stop words and sets ngram range from 1 <-> 2 
    vectorizer_model = CountVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        max_df=0.95
    )  
    
    docx_contents = [f"{doc.metadata["name"]}{doc.page_content}" for doc in db]
    
    topic_model = BERTopic(embedding_model=embedding_model,
                           vectorizer_model=vectorizer_model)
    
    topics, probs = topic_model.fit_transform(docx_contents)
    print(topic_model.get_document_info(docx_contents))
    print(topic_model.get_topic_info())
