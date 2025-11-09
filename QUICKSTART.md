# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Set Up API Key
1. Copy `env.example` to `.env`:
   ```bash
   cp env.example .env
   ```
2. Edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-key-here
   ```

### Step 3: Run the App
```bash
streamlit run src/app_streamlit.py
```

## 📊 First Steps in the App

1. **Load Data**: Click "Load Sample Dataset" in the sidebar
2. **Ask a Question**: Try "What is the average sales per region?"
3. **Explore**: Ask follow-up questions like "Plot that as a bar chart"

## 💡 Example Questions

- "Show me the top 10 products by profit"
- "What is the total sales by category?"
- "Create a bar chart of sales by region"
- "Compare average profit between regions"

## ⚠️ Troubleshooting

**"OPENAI_API_KEY is not set"**
- Make sure you created `.env` file with your API key

**Import errors**
- Run `pip install -r requirements.txt` again

**Port already in use**
- Streamlit will automatically use the next available port

---

Happy analyzing! 🎉

