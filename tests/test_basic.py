import unittest
from src.conversation_analyzer import ConversationAnalyzer
from src.categorizer import Categorizer

class TestAutoKB(unittest.TestCase):
    def setUp(self):
        self.analyzer = ConversationAnalyzer()
        self.categorizer = Categorizer()
    
    def test_preprocess_text(self):
        text = "My login isn't working!"
        processed = self.analyzer.preprocess_text(text)
        self.assertIn('login', processed)
        self.assertNotIn('my', processed)
    
    def test_categorize_issue(self):
        issue = "I can't login to my account"
        category = self.categorizer.categorize_issue(issue)
        self.assertEqual(category, 'Login & Authentication')

if __name__ == '__main__':
    unittest.main()