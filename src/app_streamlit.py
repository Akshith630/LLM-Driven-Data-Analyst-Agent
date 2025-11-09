"""
Streamlit application for LLM-Driven Data Analyst Agent.
"""

import streamlit as st
import pandas as pd
from pathlib import Path
import sys

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.config import Config
from src.data_loader import load_csv_to_df, get_basic_profile
from src.agent import DataAnalystAgent
from src.utils.logging_utils import setup_logger

logger = setup_logger()

# Page configuration
st.set_page_config(
    page_title="LLM Data Analyst",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Initialize session state
if "df" not in st.session_state:
    st.session_state.df = None
if "agent" not in st.session_state:
    st.session_state.agent = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "dataset_loaded" not in st.session_state:
    st.session_state.dataset_loaded = False


def load_sample_dataset():
    """Load sample dataset from data directory."""
    sample_path = Path("data/sample_superstore.csv")
    if sample_path.exists():
        try:
            df = load_csv_to_df(sample_path)
            st.session_state.df = df
            st.session_state.dataset_loaded = True
            st.session_state.agent = DataAnalystAgent()
            st.success("Sample dataset loaded successfully!")
            return True
        except Exception as e:
            st.error(f"Error loading sample dataset: {str(e)}")
            return False
    else:
        st.warning("Sample dataset not found. Please upload a CSV file.")
        return False


def display_dataset_info(df: pd.DataFrame):
    """Display dataset information."""
    profile = get_basic_profile(df)
    
    st.subheader("📋 Dataset Information")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Rows", profile["num_rows"])
    with col2:
        st.metric("Columns", profile["num_columns"])
    with col3:
        st.metric("Memory Usage", f"{profile['memory_usage'] / 1024:.2f} KB")
    
    st.subheader("Column Information")
    col_info_df = pd.DataFrame({
        "Column": profile["column_names"],
        "Data Type": [profile["dtypes"][col] for col in profile["column_names"]],
    })
    st.dataframe(col_info_df, use_container_width=True, hide_index=True)
    
    st.subheader("Preview (First 5 Rows)")
    st.dataframe(df.head(5), use_container_width=True)


def display_chat_message(role: str, content: dict):
    """Display a chat message with result."""
    if role == "user":
        with st.chat_message("user"):
            st.write(content["question"])
    else:  # assistant
        with st.chat_message("assistant"):
            # Explanation
            if content.get("explanation"):
                st.write(content["explanation"])
            
            # Result table
            if content.get("result") is not None:
                result = content["result"]
                if isinstance(result, pd.DataFrame):
                    st.dataframe(result, use_container_width=True)
                elif isinstance(result, pd.Series):
                    st.dataframe(result.to_frame(), use_container_width=True)
                elif isinstance(result, (int, float)):
                    st.metric("Result", result)
                else:
                    st.write(f"Result: {result}")
            
            # Visualization
            if content.get("figure") is not None:
                st.plotly_chart(content["figure"], use_container_width=True)
            
            # Error message if any
            if content.get("error"):
                st.error(f"Error: {content['error']}")
            
            # Show code (collapsible)
            if content.get("code"):
                with st.expander("View Generated Code"):
                    st.code(content["code"], language="python")


def main():
    """Main application function."""
    # Sidebar
    with st.sidebar:
        st.title("📊 LLM Data Analyst")
        st.markdown("---")
        st.markdown(
            """
            **About**
            
            Ask natural language questions about your data and get instant analysis!
            
            Upload a CSV file or use the sample dataset to get started.
            """
        )
        st.markdown("---")
        
        # File uploader
        st.subheader("📁 Load Data")
        uploaded_file = st.file_uploader(
            "Upload CSV file",
            type=["csv"],
            help="Upload a CSV file to analyze",
        )
        
        if uploaded_file is not None:
            try:
                df = load_csv_to_df(uploaded_file)
                st.session_state.df = df
                st.session_state.dataset_loaded = True
                st.session_state.agent = DataAnalystAgent()
                st.success(f"✅ Dataset loaded: {len(df)} rows, {len(df.columns)} columns")
            except Exception as e:
                st.error(f"Error loading file: {str(e)}")
        
        # Load sample dataset button
        st.markdown("---")
        if st.button("📦 Load Sample Dataset", use_container_width=True):
            load_sample_dataset()
        
        # Reset conversation button
        if st.session_state.dataset_loaded:
            st.markdown("---")
            if st.button("🔄 Reset Conversation", use_container_width=True):
                st.session_state.chat_history = []
                if st.session_state.agent:
                    st.session_state.agent.reset_conversation()
                st.rerun()
    
    # Main area
    st.title("🤖 LLM-Driven Data Analyst")
    st.markdown("Ask questions about your data in natural language!")
    
    # Check if dataset is loaded
    if not st.session_state.dataset_loaded or st.session_state.df is None:
        st.info("👆 Please upload a CSV file or load the sample dataset from the sidebar to get started.")
        st.markdown("### Example Questions:")
        st.markdown("""
        - "What is the average sales per region?"
        - "Show me the top 10 products by profit"
        - "Plot monthly total sales for 2023"
        - "What are the total sales by category?"
        """)
        return
    
    # Display dataset info
    with st.expander("📊 View Dataset Information", expanded=False):
        display_dataset_info(st.session_state.df)
    
    st.markdown("---")
    
    # Chat interface
    st.subheader("💬 Ask a Question")
    
    # Display chat history
    for message in st.session_state.chat_history:
        display_chat_message(message["role"], message["content"])
    
    # Question input
    question = st.chat_input(
        "Ask a question about your data...",
        key="question_input",
    )
    
    if question:
        # Add user message to history
        st.session_state.chat_history.append({
            "role": "user",
            "content": {"question": question},
        })
        
        # Display user message
        display_chat_message("user", {"question": question})
        
        # Process question
        with st.spinner("🤔 Analyzing your question..."):
            try:
                # Validate config
                Config.validate()
                
                # Get agent
                if st.session_state.agent is None:
                    st.session_state.agent = DataAnalystAgent()
                
                # Analyze
                result = st.session_state.agent.analyze(
                    question=question,
                    df=st.session_state.df,
                )
                
                # Prepare response content
                response_content = {
                    "question": question,
                    "explanation": result.get("explanation", ""),
                    "result": result.get("result"),
                    "figure": result.get("figure"),
                    "code": result.get("code"),
                    "error": result.get("error"),
                }
                
                # Add assistant response to history
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": response_content,
                })
                
                # Display response
                display_chat_message("assistant", response_content)
                
            except ValueError as e:
                error_msg = str(e)
                if "OPENAI_API_KEY" in error_msg:
                    st.error(
                        "⚠️ OpenAI API key not found. Please create a `.env` file with your `OPENAI_API_KEY`. "
                        "See the README for setup instructions."
                    )
                else:
                    st.error(f"Configuration error: {error_msg}")
            except Exception as e:
                logger.error(f"Error processing question: {str(e)}")
                st.error(f"An error occurred: {str(e)}")
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": {
                        "question": question,
                        "explanation": f"Error: {str(e)}",
                        "result": None,
                        "figure": None,
                        "code": None,
                        "error": str(e),
                    },
                })


if __name__ == "__main__":
    main()

