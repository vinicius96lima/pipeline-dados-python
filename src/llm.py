from openai import OpenAI
import pandas as pd
import config

def criar_cliente():
    cliente = OpenAI(api_key=config.senha_llm,
                base_url="https://api.groq.com/openai/v1")
    return cliente

def atribuir_categorias(df, cliente):
    df['Categoria'] = df['Descrição'].apply(lambda x: classificador_compras(cliente, str(x))
                if pd.notna(x) else "OUTROS")
    return df

cache = {}
def classificador_compras(cliente, descricao):
    descricao_norm = str(descricao).lower()

    regras = {
        'MANUTENCAO':['pecas', 'motor', 'oficina'],
        'ENTRETENIMENTO': ['mercadolivre', 'shopee', 'tim', 'cea', 'totalpass'],
        'ALIMENTACAO': ['carrefour']
    }
    for categoria, palavras in regras.items():
        if any(p in descricao_norm for p in palavras):
            return categoria


    if descricao in cache:
        return cache[descricao]

    prompt = f"""
    classifique a compra em uma das categorias:
    [ALIMENTACAO, TRANSPORTE, ENTRETENIMENTO, SAUDE, EDUCACAO, GASOLINA, MANUTENCAO,OUTROS]

    Compra:"{descricao}"

    Responda apenas com a categoria mais adequada, caso não consiga classificar, classifique como OUTROS
"""
    response = cliente.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    categoria = response.choices[0].message.content.strip()
    cache[descricao] = categoria
    return categoria

print("Processamento concluido")

