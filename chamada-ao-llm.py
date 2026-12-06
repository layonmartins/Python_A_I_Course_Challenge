from openai import OpenAI

client_openai = OpenAI(
    base_url="http://localhost:1235/v1",
    api_key="sk-proj-1234567890",
)

print("Thinking...")
resposta_do_llm = client_openai.chat.completions.create(
    model="google_gemma-3-1b-it",
    messages=[
        {"role": "system", "content": "Você é um assistente de IA prestativo."},
        {"role": "user", "content": "O que é IA Generativa?"}
    ],
    temperature=1.0,
)
print(resposta_do_llm.choices[0].message.content)
print("Done!")
