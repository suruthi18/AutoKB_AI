# AutoKB_AI: AI-Powered Knowledge Base Article Generator

This project implements an AI system that automatically analyzes resolved customer support conversations to extract common issues and solutions, then generates well-structured knowledge base articles with proper categorization and search optimization.

## Features

- **Conversation Analysis**: Processes customer support chat logs and extracts key issues and resolutions
- **Issue Clustering**: Groups similar problems using NLP techniques
- **Article Generation**: Creates structured KB articles with categories, tags, and search-friendly content
- **Automatic Updates**: Monitors new conversations and updates articles based on emerging patterns
- **Search Optimization**: Includes SEO-friendly titles, descriptions, and metadata

## Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the main application:
   ```bash
   python src/main.py
   ```

## Usage

1. Prepare your customer conversation data in CSV format with columns: `conversation_id`, `customer_message`, `agent_response`, `resolution_status`
2. Place data files in the `data/` directory
3. Run the analysis:
   ```python
   from src.kb_generator import KBGenerator
   
   generator = KBGenerator()
   generator.process_conversations('data/conversations.csv')
   generator.generate_articles()
   ```

## Project Structure

- `src/`: Source code
  - `main.py`: Main application entry point
  - `conversation_analyzer.py`: Analyzes customer conversations
  - `issue_extractor.py`: Extracts issues and solutions
  - `article_generator.py`: Generates KB articles
  - `categorizer.py`: Categorizes articles
- `data/`: Sample data and processed datasets
- `models/`: Trained ML models
- `docs/`: Generated knowledge base articles
- `tests/`: Unit tests

## Dependencies

- transformers: For NLP processing and text generation
- scikit-learn: For clustering and classification
- pandas: For data manipulation
- nltk: For text preprocessing
- spacy: For advanced NLP features

## License

MIT License