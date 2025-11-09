# How to Get Your OpenAI API Key

## Step-by-Step Guide

### Step 1: Sign Up / Log In to OpenAI

1. Go to **https://platform.openai.com/**
2. Click **"Sign up"** (if you don't have an account) or **"Log in"** (if you do)

### Step 2: Navigate to API Keys

1. Once logged in, click on your **profile icon** (top right)
2. Select **"API keys"** from the dropdown menu
   - OR go directly to: **https://platform.openai.com/api-keys**

### Step 3: Create a New API Key

1. Click the **"+ Create new secret key"** button
2. Give it a name (e.g., "LLM Data Analyst Project")
3. Click **"Create secret key"**
4. **⚠️ IMPORTANT**: Copy the key immediately! It looks like:
   ```
   sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   ```
   - You won't be able to see it again after closing the popup
   - If you lose it, you'll need to create a new one

### Step 4: Add Credits (If Needed)

- OpenAI requires credits in your account to use the API
- Go to **Billing** → **Add payment method** or **Add credits**
- You may get some free credits when you first sign up

### Step 5: Add the Key to Your Project

1. In your project folder, create a file named `.env` (if it doesn't exist)
2. Open the `.env` file in a text editor
3. Add this line (replace with your actual key):
   ```
   OPENAI_API_KEY=sk-proj-your-actual-key-here
   ```
4. Save the file

## Example `.env` File

Your `.env` file should look like this:

```
OPENAI_API_KEY=sk-proj-abc123def456ghi789jkl012mno345pqr678stu901vwx234yz
```

**Important Notes:**
- ✅ The key starts with `sk-` or `sk-proj-`
- ✅ It's a long string (50+ characters)
- ✅ Never share your API key publicly
- ✅ Don't commit `.env` to Git (it's already in `.gitignore`)

## Quick Setup Commands

```bash
# 1. Copy the example file
Copy-Item env.example .env

# 2. Open .env in notepad (or your preferred editor)
notepad .env

# 3. Replace "your_openai_api_key_here" with your actual key
```

## Cost Information

- **GPT-4o**: ~$2.50 per 1M input tokens, ~$10 per 1M output tokens
- **GPT-3.5-turbo**: Much cheaper (~$0.50/$1.50 per 1M tokens)
- For this project, typical queries cost **$0.01 - $0.10** each
- You can set usage limits in OpenAI dashboard

## Troubleshooting

### "Invalid API Key" Error
- Make sure you copied the **entire** key (it's very long)
- Check there are no extra spaces
- Verify the key starts with `sk-`

### "Insufficient Quota" Error
- Add payment method or credits to your OpenAI account
- Check your usage limits in the OpenAI dashboard

### Can't Find API Keys Page
- Make sure you're logged in at platform.openai.com
- Try direct link: https://platform.openai.com/api-keys

## Security Best Practices

1. ✅ Keep your `.env` file local (never upload to GitHub)
2. ✅ Don't share your API key with others
3. ✅ Rotate keys periodically
4. ✅ Set usage limits in OpenAI dashboard
5. ✅ Monitor your usage regularly

---

**Need help?** Visit https://platform.openai.com/docs/guides/production-best-practices

