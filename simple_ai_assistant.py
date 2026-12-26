# Simplest AI assistant

from openai import OpenAI
from dotenv import load_dotenv
import os 


load_dotenv() #bydefault looks for dotenv file


client = OpenAI(
    base_url=os.getenv("BASE_URL"), #ollama server
    api_key=os.getenv("API_KEY") #ollama does not require this though
)

while True: 

    user_input = input("\nUser: ")

    if user_input.lower() in ["exit", "quit","bye"]:
        print("Exiting...")
        break

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role":"user",
                "content": user_input
            }
        ]
    )

    #print the response from the LLM model
    print("Assistant: " + response.choices[0].message.content) #response from llm model qwen3:4b
    print(response.choices[0].message.role) #role of the response from llm model qwen3:4b


