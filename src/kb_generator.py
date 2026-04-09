from typing import List, Dict
from conversation_analyzer import ConversationAnalyzer
from issue_extractor import IssueExtractor
from categorizer import Categorizer
from article_generator import ArticleGenerator

class KBGenerator:
    def __init__(self):
        self.analyzer = ConversationAnalyzer()
        self.extractor = IssueExtractor()
        self.categorizer = Categorizer()
        self.generator = ArticleGenerator()
        self.generated_articles = []
    
    def process_conversations(self, file_path: str) -> List[Dict]:
        """Process conversation data and extract issues."""
        # Load and preprocess conversations
        df = self.analyzer.load_conversations(file_path)
        conversation_pairs = self.analyzer.extract_conversation_pairs(df)
        
        # Extract key issues
        key_issues = self.extractor.extract_key_issues(conversation_pairs)
        
        return key_issues
    
    def generate_articles(self, issues: List[Dict] = None) -> List[Dict]:
        """Generate KB articles from issues."""
        if issues is None:
            # Process default file
            issues = self.process_conversations('data/sample_conversations.csv')
        
        articles_info = []
        
        for issue in issues:
            # Categorize
            category = self.categorizer.categorize_issue(issue['issue'])
            tags = self.categorizer.get_category_tags(category)
            keywords = self.categorizer.get_seo_keywords(issue['issue'], category)
            
            # Generate article
            slug, content = self.generator.generate_article(issue, category, tags, keywords)
            
            # Save article
            filepath = self.generator.save_article(slug, content)
            
            article_info = {
                'title': content.split('\n')[0].replace('# ', ''),
                'slug': slug,
                'category': category,
                'tags': tags,
                'keywords': keywords,
                'frequency': issue['frequency'],
                'filepath': filepath
            }
            
            articles_info.append(article_info)
            self.generated_articles.append(article_info)
        
        # Generate index
        self.generator.generate_index(articles_info)
        
        return articles_info
    
    def get_stats(self) -> Dict:
        """Get statistics about generated articles."""
        if not self.generated_articles:
            return {
                'total_articles': 0,
                'categories': {},
                'total_conversations_processed': 0,
                'avg_frequency_per_article': 0
            }
        
        categories = {}
        total_frequency = 0
        
        for article in self.generated_articles:
            cat = article['category']
            categories[cat] = categories.get(cat, 0) + 1
            total_frequency += article['frequency']
        
        return {
            'total_articles': len(self.generated_articles),
            'categories': categories,
            'total_conversations_processed': total_frequency,
            'avg_frequency_per_article': total_frequency / len(self.generated_articles)
        }