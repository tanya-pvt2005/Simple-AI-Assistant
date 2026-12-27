# Simplest AI assistant

from openai import OpenAI
from dotenv import load_dotenv
import os 


load_dotenv() #bydefault looks for dotenv file


client = OpenAI(
    base_url=os.getenv("BASE_URL"), #ollama server
    api_key=os.getenv("API_KEY") #ollama does not require this though
)

messages = []
#System prompt to set the behavior of the assistant
messages.append({"role":"system", "content":"Act like a very humble agent. You are a helpful assistant. Always reply in one line. If you don't know the answer, say 'I don't know'."})

while True: 

    user_input = input("\nUser: ")

    messages.append({"role":"user","content":user_input})

    if user_input.lower() in ["exit", "quit","bye"]:
        print("Exiting...")
        break

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )
    messages.append({"role":"assistant","content":response.choices[0].message.content})

    #print the response from the LLM model
    print("Assistant: " + response.choices[0].message.content) #response from llm model qwen3:4b
    print(response.choices[0].message.role) #role of the response from llm model qwen3:4b


