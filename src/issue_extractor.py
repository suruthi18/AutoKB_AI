from typing import List, Dict, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

class IssueExtractor:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.clusters = {}
    
    def extract_key_issues(self, conversation_pairs: List[Dict]) -> List[Dict]:
        """Extract and cluster similar issues."""
        issues = [pair['issue'] for pair in conversation_pairs]
        
        if len(issues) < 2:
            return [{
                'cluster_id': 0,
                'issue': pair['raw_issue'],
                'solutions': [pair['raw_solution']],
                'frequency': 1,
                'conversation_ids': [pair['conversation_id']]
            } for pair in conversation_pairs]
        
        # Vectorize issues
        tfidf_matrix = self.vectorizer.fit_transform(issues)
        
        # Determine optimal number of clusters (simple heuristic)
        n_clusters = min(len(issues) // 2, 5)  # Max 5 clusters
        if n_clusters < 2:
            n_clusters = 2
        
        # Cluster issues
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        clusters = kmeans.fit_predict(tfidf_matrix)
        
        # Group conversations by cluster
        clustered_issues = {}
        for i, pair in enumerate(conversation_pairs):
            cluster_id = clusters[i]
            if cluster_id not in clustered_issues:
                clustered_issues[cluster_id] = []
            clustered_issues[cluster_id].append(pair)
        
        # Extract representative issues
        representative_issues = []
        for cluster_id, pairs in clustered_issues.items():
            # Find most central issue in cluster
            cluster_issues = [pair['issue'] for pair in pairs]
            cluster_matrix = self.vectorizer.transform(cluster_issues)
            centroid = kmeans.cluster_centers_[cluster_id]
            
            # Find issue closest to centroid
            similarities = cosine_similarity(cluster_matrix, centroid.reshape(1, -1))
            best_idx = np.argmax(similarities)
            
            representative_issues.append({
                'cluster_id': cluster_id,
                'issue': pairs[best_idx]['raw_issue'],
                'solutions': [pair['raw_solution'] for pair in pairs],
                'frequency': len(pairs),
                'conversation_ids': [pair['conversation_id'] for pair in pairs]
            })
        
        return representative_issues
    
    def extract_common_solutions(self, solutions: List[str]) -> str:
        """Extract the most common solution pattern."""
        if not solutions:
            return ""
        
        # Simple approach: return the most frequent solution
        # In a real system, you'd use more sophisticated NLP
        solution_counts = {}
        for sol in solutions:
            sol_lower = sol.lower()
            if sol_lower in solution_counts:
                solution_counts[sol_lower]['count'] += 1
            else:
                solution_counts[sol_lower] = {'text': sol, 'count': 1}
        
        most_common = max(solution_counts.values(), key=lambda x: x['count'])
        return most_common['text']