# OpenAI First API Call Project

A Python demonstration project showing how to integrate with the OpenAI API for chat completions. This project was created as a learning exercise to understand API authentication, environment variable management, and working with OpenAI's chat models.

## 🎯 Project Purpose

This is a **portfolio/demonstration project** created to showcase:
- OpenAI API integration fundamentals
- Secure API key management with environment variables
- Python virtual environment setup
- Error handling and response parsing
- Best practices for API-based projects

## Prerequisites

- Python 3.7 or higher
- An OpenAI API key from [platform.openai.com](https://platform.openai.com/api-keys)

## Setup Instructions

### 1. Get Your OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Click "Create new secret key"
3. Give it a name (e.g., "First API Call")
4. Copy the key immediately (you won't be able to see it again!)

### 2. Configure Your API Key

Create a `.env` file in the project root directory:

```bash
# Copy the example file
cp .env.example .env
```

Then open `.env` and replace `your-api-key-here` with your actual API key:

```
OPENAI_API_KEY=sk-proj-...your-actual-key...
```

**Important:** Never commit your `.env` file to version control. It's already included in `.gitignore`.

### 3. Install Dependencies

The virtual environment and dependencies have already been set up for you! If you need to reinstall:

```powershell
pip install -r requirements.txt
```

## Running Your First API Call

Run the example script:

```powershell
python first_api_call.py
```

This will:
- Connect to the OpenAI API using your key
- Send a simple chat message
- Display the AI's response
- Show usage statistics (tokens used, model, etc.)

## Understanding the Code

The `first_api_call.py` script demonstrates:

1. **Loading your API key** from the `.env` file
2. **Creating an OpenAI client** instance
3. **Making a chat completion request** with:
   - A system message (defines the AI's behavior)
   - A user message (your actual prompt)
   - Model selection (gpt-3.5-turbo by default)
   - Temperature and token settings
4. **Handling the response** and displaying results

## Next Steps

### Try Different Prompts

Modify the user message in `first_api_call.py`:

```python
{
    "role": "user",
    "content": "Your custom prompt here!"
}
```

### Try Different Models

Change the model parameter:

```python
model="gpt-4"  # or "gpt-4-turbo-preview", "gpt-3.5-turbo", etc.
```

### Adjust Parameters

- **temperature** (0.0-2.0): Controls randomness. Lower = more focused, Higher = more creative
- **max_tokens**: Maximum length of the response
- **top_p** (0.0-1.0): Alternative to temperature for controlling randomness

## Troubleshooting

### "Import could not be resolved" errors
- Make sure dependencies are installed: `pip install -r requirements.txt`
- Ensure you're using the correct Python environment

### "Authentication error" or "Incorrect API key"
- Check that your `.env` file exists
- Verify your API key is correctly copied (no extra spaces)
- Make sure your API key starts with `sk-`

### "Rate limit" or "quota exceeded" errors
- Check your OpenAI account has available credits
- Visit https://platform.openai.com/account/billing to add credits

### "Model not found" errors
- You may need access to certain models (like GPT-4)
- Try using "gpt-3.5-turbo" which is available to all users

## Project Structure

```
OpenAI First API Call/
├── .env                    # Your API key (create this!)
├── .env.example            # Template for .env file
├── .gitignore             # Keeps sensitive files out of git
├── requirements.txt        # Python dependencies
├── first_api_call.py      # Main example script
└── README.md              # This file
```

## Resources

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [OpenAI API Keys](https://platform.openai.com/api-keys)
- [OpenAI Pricing](https://openai.com/pricing)
- [OpenAI Playground](https://platform.openai.com/playground) - Test prompts in your browser

## Cost Information

API calls are charged based on the number of tokens used:
- GPT-3.5-turbo: ~$0.002 per 1K tokens
- GPT-4: Varies by model version

The example call typically uses ~50-100 tokens, costing less than $0.01.

## Security Best Practices

1. ✅ Store API keys in `.env` files (never in code)
2. ✅ Add `.env` to `.gitignore`
3. ✅ Never share or commit your API keys
4. ✅ Rotate keys if accidentally exposed
5. ✅ Set usage limits in your OpenAI account

---

**Happy coding! 🚀** You've successfully set up your first OpenAI API project!
