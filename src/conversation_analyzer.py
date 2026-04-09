import pandas as pd
import re
from typing import List, Dict
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

class ConversationAnalyzer:
    def __init__(self):
        # Download NLTK data if not present
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt')
        try:
            nltk.data.find('corpora/stopwords')
        except LookupError:
            nltk.download('stopwords')
        
        self.stop_words = set(stopwords.words('english'))
    
    def load_conversations(self, file_path: str) -> pd.DataFrame:
        """Load conversations from CSV file."""
        df = pd.read_csv(file_path)
        
        # Check if required columns exist
        required_columns = ['conversation_id', 'customer_message', 'agent_response', 'resolution_status']
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            raise ValueError(f"CSV file is missing required columns: {', '.join(missing_columns)}")
        
        # Filter only resolved conversations
        df = df[df['resolution_status'].str.lower().str.strip() == 'resolved']
        return df
    
    def preprocess_text(self, text: str) -> str:
        """Clean and preprocess text for analysis."""
        # Convert to lowercase
        text = text.lower()
        # Remove special characters and numbers
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        # Tokenize
        tokens = word_tokenize(text)
        # Remove stopwords
        tokens = [word for word in tokens if word not in self.stop_words]
        # Join back
        return ' '.join(tokens)
    
    def extract_conversation_pairs(self, df: pd.DataFrame) -> List[Dict]:
        """Extract issue-solution pairs from conversations."""
        pairs = []
        for _, row in df.iterrows():
            issue = self.preprocess_text(row['customer_message'])
            solution = self.preprocess_text(row['agent_response'])
            pairs.append({
                'conversation_id': row['conversation_id'],
                'issue': issue,
                'solution': solution,
                'raw_issue': row['customer_message'],
                'raw_solution': row['agent_response']
            })
        return pairs