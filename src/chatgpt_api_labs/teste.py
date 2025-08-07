from ollama import chat
from ollama import ChatResponse

response: ChatResponse = chat(model='llama3.1:8b', messages=[
    {
        'role': 'user',
        'content': 'Me dê informações resumidas sobre a cidade de Belém do Pará.'
    },
])

print(response['message']['content'])
