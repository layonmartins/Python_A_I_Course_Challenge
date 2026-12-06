from openai import OpenAI

client_openai = OpenAI(
    base_url="http://localhost:1235/v1",
    api_key="add your api key here",
)

def recebe_linha_e_retorna_json(linha):
    resposta_do_llm = client_openai.chat.completions.create(
        model="google_gemma-3-1b-it",
        messages=[
            {"role": "system", "content": """
            Você é um especialista em análise de dados e conversão de dados para JSON.
            Você receberá uma linha de texto que é uma resenha de um aplicativo em um marketplace online.
            Eu quero que você analise essa resenha, e me retorne um JSON com as seguintes chaves:
            - 'usuario': o nome do usuário que fez a resenha
            - 'resenha_original': a resenha no idioma original que você recebeu
            - 'resenha_pt': a resenha traduzida para o português
            - 'avaliacao': uma avaliação se essa resenha foi 'Positiva', 'Negativa' ou 'Neutra' (apenas uma dessas opções)

            Exemplo de entrada:
            '28942747$Pedro Silva$This is a positive review for the app'
            Exemplo de saída:
            {
                "id": "28942747",
                "usuario": "Pedro Silva",
                "resenha_original": "This is a positive review for the app",
                "resenha_pt": "Esta é uma resenha positiva para o aplicativo",
                "avaliacao": "POSITIVA"
            }
            Regra importante: você deve retornar o JSON completo, sem nenhum outro texto além do JSON.
            """},
            {"role": "user", "content": f"Resenha: {linha}"}
        ],
        temperature=0.0
    )
    conteudo = resposta_do_llm.choices[0].message.content or ""
    print()
    print(conteudo.replace("```json", "").replace("```", "").strip())
    print()

    return conteudo.replace("```json", "").replace("```", "").strip()