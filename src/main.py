import streamlit as st
import pandas as pd
import os
from kb_generator import KBGenerator
import plotly.express as px

def main():
    st.title("🤖 AutoKB_AI: Knowledge Base Article Generator")
    st.markdown("Automatically generate knowledge base articles from customer support conversations")
    
    # Initialize generator
    generator = KBGenerator()
    
    # Sidebar
    st.sidebar.header("Settings")
    data_file = st.sidebar.file_uploader("Upload conversation data (CSV)", type=['csv'])
    
    if st.sidebar.button("Generate Knowledge Base"):
        with st.spinner("Analyzing conversations and generating articles..."):
            try:
                if data_file is not None:
                    # Save uploaded file temporarily
                    temp_path = "data/temp_conversations.csv"
                    os.makedirs("data", exist_ok=True)
                    with open(temp_path, 'wb') as f:
                        f.write(data_file.getvalue())
                    
                    # Debug: check if file was saved correctly
                    df_check = pd.read_csv(temp_path)
                    st.info(f"Uploaded file has columns: {df_check.columns.tolist()}")
                    
                    issues = generator.process_conversations(temp_path)
                else:
                    # Use sample data
                    issues = generator.process_conversations('data/sample_conversations.csv')
                
                articles = generator.generate_articles(issues)
                st.success(f"Generated {len(articles)} knowledge base articles!")
                
                # Display stats
                stats = generator.get_stats()
                if stats and 'total_articles' in stats:
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Total Articles", stats['total_articles'])
                    with col2:
                        st.metric("Conversations Processed", stats['total_conversations_processed'])
                    with col3:
                        st.metric("Avg Cases per Article", f"{stats['avg_frequency_per_article']:.1f}")
                    
                    # Category distribution
                    if stats.get('categories'):
                        fig = px.pie(values=list(stats['categories'].values()), 
                                   names=list(stats['categories'].keys()),
                                   title="Articles by Category")
                        st.plotly_chart(fig)
                
                # Show generated articles
                st.header("Generated Articles")
                for article in articles:
                    with st.expander(f"{article['title']} ({article['frequency']} cases)"):
                        st.write(f"**Category:** {article['category']}")
                        st.write(f"**Tags:** {', '.join(article['tags'])}")
                        st.write(f"**Keywords:** {', '.join(article['keywords'])}")
                        
                        # Show article content
                        try:
                            with open(article['filepath'], 'r') as f:
                                content = f.read()
                            st.markdown(content)
                        except FileNotFoundError:
                            st.error("Article file not found")
                
            except Exception as e:
                st.error(f"Error generating articles: {str(e)}")
                st.info("Please ensure your CSV file has these columns: conversation_id, customer_message, agent_response, resolution_status")
    
    # Sample data preview
    st.header("Sample Data Preview")
    try:
        df = pd.read_csv('data/sample_conversations.csv')
        st.dataframe(df.head())
        st.info(f"Sample dataset contains {len(df)} conversations")
    except FileNotFoundError:
        st.warning("Sample data not found. Please upload your own CSV file.")
    
    # Instructions
    st.header("How to Use")
    st.markdown("""
    1. **Prepare your data**: CSV file with columns `conversation_id`, `customer_message`, `agent_response`, `resolution_status`
    2. **Upload or use sample**: Upload your data or use the provided sample
    3. **Generate articles**: Click the button to analyze conversations and create KB articles
    4. **View results**: Browse generated articles organized by category
    
    The system will:
    - Extract common issues from resolved conversations
    - Cluster similar problems
    - Generate SEO-optimized articles
    - Categorize content automatically
    """)

if __name__ == "__main__":
    main()