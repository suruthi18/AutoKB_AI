from typing import Dict, List
import re

class Categorizer:
    def __init__(self):
        # Define category keywords
        self.categories = {
            'Login & Authentication': ['login', 'password', 'sign in', 'authentication', 'account'],
            'File Upload & Download': ['upload', 'download', 'file', 'attachment', 'size'],
            'User Interface & Navigation': ['menu', 'settings', 'interface', 'navigation', 'button'],
            'Search & Discovery': ['search', 'find', 'results', 'query'],
            'Performance & Crashes': ['crash', 'slow', 'freeze', 'performance', 'error'],
            'Account Management': ['email', 'profile', 'change', 'update']
        }
    
    def categorize_issue(self, issue_text: str) -> str:
        """Categorize an issue based on keywords."""
        issue_lower = issue_text.lower()
        
        # Count matches for each category
        category_scores = {}
        for category, keywords in self.categories.items():
            score = 0
            for keyword in keywords:
                if keyword in issue_lower:
                    score += 1
            if score > 0:
                category_scores[category] = score
        
        if category_scores:
            # Return category with highest score
            return max(category_scores, key=category_scores.get)
        else:
            return 'General Support'
    
    def get_category_tags(self, category: str) -> List[str]:
        """Get relevant tags for a category."""
        tag_mapping = {
            'Login & Authentication': ['login', 'password', 'security'],
            'File Upload & Download': ['files', 'upload', 'download'],
            'User Interface & Navigation': ['ui', 'navigation', 'usability'],
            'Search & Discovery': ['search', 'find', 'discovery'],
            'Performance & Crashes': ['performance', 'bugs', 'stability'],
            'Account Management': ['account', 'profile', 'settings']
        }
        return tag_mapping.get(category, ['general'])
    
    def get_seo_keywords(self, issue_text: str, category: str) -> List[str]:
        """Generate SEO-friendly keywords."""
        base_keywords = self.get_category_tags(category)
        
        # Extract key nouns from issue text (simple approach)
        words = re.findall(r'\b\w+\b', issue_text.lower())
        # Filter common words and add relevant ones
        additional_keywords = [word for word in words if len(word) > 3 and word not in ['that', 'with', 'have', 'this', 'from']]
        
        return list(set(base_keywords + additional_keywords[:3]))  # Limit to avoid spam