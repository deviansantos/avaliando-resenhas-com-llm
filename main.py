import json
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(
    base_url='https://api.openai.com/v1',
    api_key=os.getenv('OPENAI_API_KEY'),
)

lista_resenhas_originais = []
lista_de_dicionarios_resenhas = []


def acessar_arquivo():
    try:
        with open('./resenhas.txt', 'r') as resenhas_txt:
            for resenha in resenhas_txt:
                lista_resenhas_originais.append(resenha)
        print("O arquivo 'resenhas.txt' foi lido e as resenhas foram adicionadas à lista.")
    except FileNotFoundError:
        print("Arquivo não encontrado.")
    except Exception as erro:
        print(erro)

def obter_lista_de_resenhas():
    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            input=f"""
            A lista enviada a você contém uma série de resenhas com ID, usuário e a resenha original separados por '$'. 
            Cada item da lista é uma resenha independente, de um usuário independente.
            O seu trabalho é coletar essas informações. 
            Em seguida, traduzir a resenha originial para Português brasileiro.
            Depois, categorizar a resenha em: positiva, negativa ou neutro.
            Após isso, retorne essa resenha APENAS no formato JSON.
            Sem comentários ou declarações adicionais.

            Exemplo:
                sequencia_numerica$nome_e_sobrenome$corpo_da_resenha

              "usuario":
                "id": "sequencia_numerica",
                "nome": "nome_e_sobrenome",
                "resenha_original": "corpo_da_resenha",
                "resenha_traduzida": "traducao_da_resenha",
                "avaliacao": "avaliacao",

            Segue a lista de resenhas: {lista_resenhas_originais}"""
        )
        lista_de_resenhas_json = response.output_text
        lista_de_resenhas_limpas = lista_de_resenhas_json.replace("```json", "```").replace("```", "")
        lista_de_resenhas = json.loads(lista_de_resenhas_limpas)
        return lista_de_resenhas

    except Exception as erro:
        print(erro)


def retornar_informacoes(resenhas):
    for usuario in resenhas:
        print("=" * 30)
        print("Usuário: ", usuario['usuario']['nome'])
        print("Avaliação", usuario['usuario']['avaliacao'])
        print("Resenha original: ", usuario['usuario']['resenha_original'])
        print("Resenha traduzida: ", usuario['usuario']['resenha_traduzida'])
        print("=" * 30)


acessar_arquivo()
retornar_informacoes(obter_lista_de_resenhas())