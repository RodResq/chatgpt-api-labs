import requests
from ollama import chat
from ollama import ChatResponse

def dados():
    return requests.get("curl wttr.in/London").json()

response: ChatResponse  = chat(
    model='llama3.1:8b',
    messages=[{
        'role': 'user',
        'content': f'Analise estes dados meteorológicos: {dados}'
    }]
)

print(response['message']['content'])