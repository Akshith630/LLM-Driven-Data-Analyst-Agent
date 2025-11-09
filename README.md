# LLM-Driven Data Analyst Agent

A ChatGPT-like application that analyzes tabular data via natural language. Upload a CSV file or connect to a database, ask questions in plain English, and get instant analysis with visualizations.

## 🎯 Features

- **Natural Language Queries**: Ask questions about your data in plain English
- **Automatic Code Generation**: LLM generates and executes safe Pandas/SQL code
- **Interactive Visualizations**: Automatic chart generation (bar, line, scatter, pie, etc.)
- **Conversational Context**: Follow-up questions that reference previous analysis
- **Safe Code Execution**: Built-in safety checks to prevent malicious code execution
- **Clean Web UI**: Beautiful Streamlit interface for easy interaction

## 🛠️ Tech Stack

- **Python 3.10+**
- **OpenAI GPT-4o** (or compatible models)
- **Pandas** for data manipulation
- **Plotly** for interactive visualizations
- **Streamlit** for web UI
- **SQLAlchemy** (optional) for SQL database support

## 📋 Prerequisites

- Python 3.10 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

## 🚀 Quick Start

### 1. Clone or Download the Project

```bash
cd "path/to/LLM Project"
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables

Create a `.env` file in the project root:

```bash
# Copy the example file
cp env.example .env
```

Then edit `.env` and add your OpenAI API key:

```
OPENAI_API_KEY=your_openai_api_key_here
```

Optional configuration:
```
OPENAI_MODEL=gpt-4o
OPENAI_TEMPERATURE=0.7
```

### 4. Run the Application

```bash
streamlit run src/app_streamlit.py
```

The app will open in your default web browser at `http://localhost:8501`

## 📖 Usage

### Loading Data

1. **Upload CSV**: Use the sidebar file uploader to upload a CSV file
2. **Load Sample**: Click "Load Sample Dataset" to use the included sample data

### Asking Questions

Once your data is loaded, you can ask questions like:

- "What is the average sales per region?"
- "Show me the top 10 products by profit"
- "Plot monthly total sales for 2023"
- "What are the total sales by category?"
- "Compare sales between regions"
- "Create a bar chart of profit by sub-category"

### Features

- **Conversational**: Ask follow-up questions that reference previous results
- **Visualizations**: The system automatically creates charts when appropriate
- **Code Transparency**: View the generated code in an expandable section
- **Error Handling**: Clear error messages if something goes wrong

## 📁 Project Structure

```
LLM Project/
├── README.md
├── requirements.txt
├── env.example
├── .env                    # Create this file with your API key
├── data/
│   └── sample_superstore.csv
└── src/
    ├── __init__.py
    ├── config.py           # Configuration and env loading
    ├── data_loader.py      # CSV loading and profiling
    ├── llm_client.py       # OpenAI API wrapper
    ├── agent.py            # Main analysis agent
    ├── visualization.py    # Plotting utilities
    ├── app_streamlit.py    # Streamlit UI
    └── utils/
        ├── __init__.py
        ├── logging_utils.py
        ├── schema_utils.py
        └── safety.py       # Code safety validation
```

## 🔒 Safety Features

The system includes multiple safety mechanisms:

- **Static Code Analysis**: Checks for dangerous operations before execution
- **Restricted Execution**: Only allows whitelisted modules (pandas, numpy, plotly)
- **No File I/O**: Prevents file system access
- **No Network Access**: Blocks network operations
- **No System Calls**: Prevents subprocess and system commands

## 🎨 Example Queries

Here are some example questions you can ask:

**Basic Analysis:**
- "What is the total sales?"
- "How many rows are in the dataset?"
- "Show me the first 10 rows"

**Aggregations:**
- "What is the average profit by region?"
- "Show total sales grouped by category"
- "What are the top 5 products by sales?"

**Visualizations:**
- "Plot sales by region as a bar chart"
- "Create a line chart showing monthly sales trends"
- "Show me a pie chart of sales by category"

**Complex Queries:**
- "Compare average sales between the East and West regions"
- "Show products with profit greater than 1000"
- "What is the correlation between sales and profit?"

## 🚧 Future Enhancements

- [ ] SQL database support (SQLite, PostgreSQL, MySQL)
- [ ] RAG (Retrieval-Augmented Generation) for better context
- [ ] Export results to CSV/Excel
- [ ] User authentication
- [ ] Multi-user support
- [ ] Custom visualization templates
- [ ] Data preprocessing suggestions
- [ ] Model selection (GPT-3.5, GPT-4, Claude, etc.)
- [ ] Conversation history persistence
- [ ] Batch query processing

## 🐛 Troubleshooting

### "OPENAI_API_KEY is not set"

Make sure you've created a `.env` file in the project root with your API key:
```
OPENAI_API_KEY=sk-your-key-here
```

### "Module not found" errors

Install all dependencies:
```bash
pip install -r requirements.txt
```

### Code execution errors

If the generated code fails:
- The system will automatically retry with error feedback
- Check the "View Generated Code" section to see what was attempted
- Try rephrasing your question more clearly

### Streamlit not found

Install Streamlit:
```bash
pip install streamlit
```

## 📝 License

This project is open source and available for educational and portfolio purposes.

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## 📧 Support

For questions or issues, please open an issue on the project repository.

---

**Built with ❤️ using Python, OpenAI, and Streamlit**

