# Desafio Final (usando uma IDE)


# 1 - Carregar um arquivo .txt, onde cada linha será um elemento de uma lista do Python.
# 2 - Mandá-la ao modelo que você está rodando localmente para extrair, em formato JSON, onde cada item terá "usuario", "resenha original", "resenha_pt", "avaliacao" (POSITIVA, NEGATIVA ou NEUTRA).
#3 - Transformar a resposta do modelo em uma lista de dicionários Python.
#4 - Criar uma função que, dada uma lista de dicionários, percorre a lista faz 2 coisas:
    # a) conta a quantidade de avaliações positivas, negativas e neutras;
    # b) une cada item dessa lista em uma variável do tipo string com algum separador.
# Ao final, retorna ambas as coisas. """

# ------------------------------------- / / --------------------------------------------

# Resolução:
# Run on terminal before to execute:
# Enable LM Studio Local model on Settings > API de modelos locais
# sudo apt install python3.14-venv
# python3 -m venv .venv
# pip install -q openai
# source .venv/bin/activate
# python3 ./Desafio_resenhas-app-gpt.py

# ------------------------------------- / / --------------------------------------------
print("# ------------------------------------- / / --------------------------------------------")
print()
# 1 - Carregar um arquivo .txt, onde cada linha será um elemento de uma lista do Python.
print("1 - Carregar um arquivo .txt, onde cada linha será um elemento de uma lista do Python:")
print()

review_list = []
with open("resenhas-app-gpt.txt", "r", encoding="utf-8") as review_txt:
    for line in review_txt:
        review_list.append(line.strip())
print(review_list)
print()


# ------------------------------------- / / --------------------------------------------


# 2 - Mandá-la ao modelo que você está rodando localmente para extrair, em formato JSON, onde cada item terá "usuario", "resenha original", "resenha_pt", "avaliacao" (POSITIVA, NEGATIVA ou NEUTRA).
print("# ------------------------------------- / / --------------------------------------------")
print()
print("2 -  Mandá-la ao modelo que você está rodando localmente para extrair, em formato JSON...:")

import time
from openai import OpenAI

client_openai = OpenAI(
    base_url="http://localhost:1235/v1",
    api_key="sk-proj-1234567890",
)

inicio = time.perf_counter()

response_llm = client_openai.responses.create(
    model="google_gemma-3-1b-it",
    input=f"""Vou te enviar uma lista de resenhas -> {review_list}
    
    Nota: Me retorne em formato JSON limpo!
    
    Para cada item da lista, retorne um item do json contendo "id", "usuario", "resenha original", "resenha_pt", "avaliacao" (POSITIVA, NEGATIVA ou NEUTRA).
    Nota: O caracter '$' separa o id | usuario | resenha
    
    Exemplo:
    item 0 -> review_list[0] : 53409593$Safoan Riyad$J'aimais bien ChatGPT. Mais la derniÃ¨re mise Ã  jour a tout gÃ¢chÃ©. Elle a tout oubliÃ©.
    item 1 -> review_list[1] : 39485494$Habimana Therese$This app is very important but sometimes it gives lies
    retorno ->
    [
        {{
            "id": "53409593",
            "usuario": "Safoan Riyad",
            "resenhaOriginal": "J'aimais bien ChatGPT. Mais la derniÃ¨re mise Ã  jour a tout gÃ¢chÃ©. Elle a tout oubliÃ©.",
            "resenhaPt": "Eu gostava do ChatGPT. Mas a última atualização estragou tudo. Ele esqueceu de tudo.",
            "avaliacao": "NEGATIVA",
        }},
        {{
            "id": "39485494",
            "usuario": "Habimana Therese",
            "resenhaOriginal": "This app is very important but sometimes it gives lies",
            "resenhaPt": "Este aplicativo é muito importante, mas às vezes dá mentiras.",
            "avaliacao": "NEUTRA",
        }}
    ]
    """,
    temperature=0.1,
)

def calcular_tokens_por_segundo(inicio: float, duracao: float, output_tokens: int | None) -> float | None:
    """Calcula a taxa de tokens por segundo com base no tempo inicial e na duração em segundos."""
    _ = inicio  # mantido como parâmetro conforme solicitado
    if not output_tokens or output_tokens <= 0 or duracao <= 0:
        return None
    return output_tokens / duracao
    

duracao = time.perf_counter() - inicio
usage = getattr(response_llm, "usage", None)
output_tokens = getattr(usage, "output_tokens", None) if usage else None
tok_por_seg = calcular_tokens_por_segundo(inicio, duracao, output_tokens)

print()
print(response_llm.output_text)
print()

def segundos_para_minutos_str(segundos: float) -> str:
    if segundos < 0:
        return "00:00"
    minutos, resto = divmod(int(round(segundos)), 60)
    return f"{minutos:02d}:{resto:02d}"
    
if tok_por_seg is not None:
    print(f"\nVelocidade: {tok_por_seg:.2f} tokens/s ({output_tokens} tokens em {segundos_para_minutos_str(duracao)})")
else:
    print(f"\nTempo total: {duracao:.2f}s (quantidade de tokens indisponível ou duração inválida)")
print()


# ------------------------------------- / / --------------------------------------------


# 3 - Transformar a resposta do modelo em uma lista de dicionários Python.
print("# ------------------------------------- / / --------------------------------------------")
print()
print("3 - Transformar a resposta do modelo em uma lista de dicionários Python:")
print()

import json

list_of_reviews = json.loads(response_llm.output_text.replace("```json", "").replace("```", ""))
print(list_of_reviews)
print()



# ------------------------------------- / / --------------------------------------------



# 4 - Criar uma função que, dada uma lista de dicionários, percorre a lista faz 2 coisas:
    # a) conta a quantidade de avaliações positivas, negativas e neutras;
    # b) une cada item dessa lista em uma variável do tipo string com algum separador.
print("# ------------------------------------- / / --------------------------------------------")
print()
print("""4 - Criar uma função que, dada uma lista de dicionários, percorre a lista faz 2 coisas:
     a - conta a quantidade de avaliações positivas, negativas e neutras;
     b - une cada item dessa lista em uma variável do tipo string com algum separador""")

def categorizeListOfDictReview(itens: list[dict]) -> str:
    if not itens:
        return "Nenhum item encontrado."
        
    print()
    print(f"Total de items: {len(itens)}")
    print()
    
    separator = "##############################"
    stringAttached = ""
    
    positivas = 0
    neutras = 0
    negativas = 0
    
    
    
    for review in itens:
        rating = review["avaliacao"]
        match rating:
            case "POSITIVA":
                positivas += 1
            case "NEUTRA":
                neutras += 1
            case "NEGATIVA":
                negativas += 1
                
        stringAttached += str(review) + separator
                
    print(f"positivas: {positivas}")
    print(f"neutras: {neutras}")
    print(f"negativas: {negativas}")
    print()
        
    return stringAttached.removesuffix(separator)

print(categorizeListOfDictReview(list_of_reviews))
