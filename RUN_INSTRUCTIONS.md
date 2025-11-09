# How to Run the LLM Data Analyst App

## Step-by-Step Instructions

### Step 1: Install Dependencies

Open your terminal/PowerShell in the project directory and run:

```bash
pip install -r requirements.txt
```

This will install all required packages:
- pandas, numpy (data handling)
- openai (LLM API)
- plotly (visualizations)
- streamlit (web UI)
- python-dotenv (environment variables)

### Step 2: Set Up Your OpenAI API Key

1. **Create a `.env` file** in the project root directory:
   ```bash
   # On Windows PowerShell:
   Copy-Item env.example .env
   
   # Or manually create a file named `.env`
   ```

2. **Edit the `.env` file** and add your OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-actual-api-key-here
   ```
   
   > **Get your API key**: Visit https://platform.openai.com/api-keys
   > 
   > **Important**: Replace `sk-your-actual-api-key-here` with your actual key!

3. **Optional**: You can also set the model (default is gpt-4o):
   ```
   OPENAI_MODEL=gpt-4o
   OPENAI_TEMPERATURE=0.7
   ```

### Step 3: Run the Application

In your terminal/PowerShell, run:

```bash
streamlit run src/app_streamlit.py
```

The app will:
- Start a local web server
- Automatically open in your default browser at `http://localhost:8501`
- If it doesn't open automatically, copy the URL from the terminal

### Step 4: Use the App

1. **Load Data**:
   - Click "📦 Load Sample Dataset" in the sidebar, OR
   - Upload your own CSV file using the file uploader

2. **Ask Questions**:
   - Type your question in the chat input at the bottom
   - Examples:
     - "What is the average sales per region?"
     - "Show me the top 10 products by profit"
     - "Plot monthly total sales as a bar chart"

3. **View Results**:
   - See tables, charts, and explanations
   - Click "View Generated Code" to see the Pandas code that was executed

## Troubleshooting

### ❌ "OPENAI_API_KEY is not set"
- Make sure you created a `.env` file (not `env.example`)
- Check that the file is in the project root directory
- Verify the key is on the correct line: `OPENAI_API_KEY=sk-...`

### ❌ "Module not found" errors
- Run: `pip install -r requirements.txt`
- Make sure you're using Python 3.10 or higher

### ❌ "Streamlit not found"
- Install Streamlit: `pip install streamlit`
- Or reinstall all dependencies: `pip install -r requirements.txt`

### ❌ Port already in use
- Streamlit will automatically try the next port (8502, 8503, etc.)
- Or stop the other Streamlit instance

### ❌ Import errors when running
- Make sure you're running from the project root directory
- The command should be: `streamlit run src/app_streamlit.py`

## Quick Test

After setup, test with these commands:

```bash
# Verify Python version (should be 3.10+)
python --version

# Verify packages installed
python -c "import streamlit; import pandas; import openai; print('All packages OK!')"

# Run the app
streamlit run src/app_streamlit.py
```

## Expected Output

When you run `streamlit run src/app_streamlit.py`, you should see:

```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.x.x:8501
```

The app will open automatically in your browser!

---

**Need help?** Check the README.md for more details.

