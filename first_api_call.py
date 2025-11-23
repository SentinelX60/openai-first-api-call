"""
OpenAI API First Call Example
This script demonstrates how to make your first API call to OpenAI's Chat Completion API.
"""

import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize the OpenAI client with your API key
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def main():
    """Make your first API call to OpenAI."""
    
    print("Making your first OpenAI API call...\n")
    
    try:
        # Create a chat completion
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",  # You can also use "gpt-4" or other models
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant."
                },
                {
                    "role": "user",
                    "content": "Hello! This is my first API call. Can you tell me something interesting about AI?"
                }
            ],
            max_tokens=150,
            temperature=0.7
        )
        
        # Extract and print the response
        assistant_message = response.choices[0].message.content
        print("Response from OpenAI:")
        print("-" * 50)
        print(assistant_message)
        print("-" * 50)
        
        # Print some metadata about the response
        print(f"\nModel used: {response.model}")
        print(f"Tokens used: {response.usage.total_tokens}")
        print(f"  - Prompt tokens: {response.usage.prompt_tokens}")
        print(f"  - Completion tokens: {response.usage.completion_tokens}")
        
    except Exception as e:
        print(f"Error occurred: {e}")
        print("\nMake sure you have:")
        print("1. Created a .env file with your OPENAI_API_KEY")
        print("2. Added credits to your OpenAI account")
        print("3. Installed required packages (pip install -r requirements.txt)")

if __name__ == "__main__":
    main()
