from google import genai

# O cliente busca automaticamente a variável de ambiente GEMINI_API_KEY
client = genai.Client()

response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents='Olá! Você está funcionando corretamente?',
)

print(response.text)
