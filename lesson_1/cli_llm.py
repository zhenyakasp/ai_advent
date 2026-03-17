from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
import os
import sys

def cli_llm_chat():
    env_path = Path(".env.local")

    if not env_path.is_file():
        print("Ошибка: файл .env.local не найден")
        sys.exit(1)

    load_dotenv(env_path)

    api_key = os.getenv("API_KEY")
    if not api_key:
        print("Ошибка: переменная API_KEY отсутствует в .env.local")
        sys.exit(1)

    print("The chat has started! To end the conversation, enter 'exit'")

    while True: 
        user_input = input("Message: ")

        if user_input.lower() == "exit":
            print("Conversation is over, goodbye!")
            break
        
        print(f"You: {user_input}")

        client = OpenAI(api_key = api_key)
        
        response = client.responses.create(
            model="gpt-5-nano",
            input=f"{user_input}"
        )
        print(f"LLM: {response.output_text}")

if __name__ == "__main__":
    cli_llm_chat()