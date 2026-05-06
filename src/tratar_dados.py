from src.main import *
import pandas as pd
from src.insert_sql import insert_sql
from src.llm import criar_cliente, atribuir_categorias
from carga_planilha import inserir_dados_xlsx

arquivo_buffer, nome_arquivo = verificacao_email()


def tratar_nu(arquivo_pandas, hash_arquivo, nome_arquivo):
    df = pd.read_csv(arquivo_pandas)
    df[['Descrição', 'Parcelas']] = df['title'].str.split(' - ', n=1, expand=True)
    df['Parcelas'] = df['title'].str.extract(r'(Parcela \d+/\d+)')
    df['Parcelas'] = df['Parcelas'].where(df['Parcelas'].str.contains('Parcela', case=False, na=False), 0)
    df.rename(columns={'date': 'Data de compra'}, inplace=True)
    df.rename(columns={'amount': 'Valor'}, inplace=True)
    df["Valor"] = (df["Valor"].replace(r"[R$\s\.]", "", regex=True).astype(float))
    df.drop(columns={'title'}, inplace=True)
    df = df[['Data de compra', 'Descrição', 'Parcelas', 'Valor']]
    df["Hash_Arquivo"] = hash_arquivo
    mes_ref = os.path.splitext(nome_arquivo)[0]
    partes = mes_ref.split(" ")
    mes = partes[2]
    ano = partes[3]
    df["Mes_Referencia"] = f'{mes} {ano}'
    df["Data de compra"] = pd.to_datetime(df["Data de compra"], format='%Y-%m-%d')
    df = df[~(
            (df['Valor']< 0) &
            (df['Descrição'].str.contains('Pagamento recebido', case=False, na=False))
    )]

    return df


def tratar_c6(arquivo_pandas, hash_arquivo, nome_arquivo):
    # Manipulamos o dataframe em listas para conseguir selecionar o que é necessário
    df = pd.read_excel(arquivo_pandas, skiprows=1)
    cols = list(df.columns)
    cols_filtradas = cols[:-3] + [cols[-1]]
    df = df[cols_filtradas]

    #Tratando as colunas
    df["Hash_Arquivo"] = hash_arquivo
    df.rename(columns={'Valor (em R$)': 'Valor'}, inplace=True)
    df.rename(columns={'Parcela': 'Parcelas'}, inplace=True)
    df["Valor"] = (
        df["Valor"]
        .replace(r"[R$\s\.]", "", regex=True)
        .astype(float)
    )
    mes_ref = os.path.splitext(nome_arquivo)[0]
    partes = mes_ref.split(" ")
    mes = partes[2]
    ano = partes[3]
    df["Mes_Referencia"] = f'{mes} {ano}'
    df["Data de compra"] = pd.to_datetime(df["Data de compra"],
                                          dayfirst=True,
                                          errors="coerce")
    df["Final do Cartão"] = pd.to_numeric(df["Final do Cartão"],
                                          errors="coerce")
    #Classificando o modelo de compra
    cartoes = {3982: "Fisico",
               4159: "Virtual"
               }
    df["Tipo Cartão"] = df["Final do Cartão"].map(cartoes)
    df = df[df['Valor'] >= 0]
    return df

if arquivo_buffer:
    hash_arquivo = gerar_hash_arquivo(arquivo_buffer, nome_arquivo)

    if "c6" in nome_arquivo.lower():
        arquivo_pandas = open_excel_discriptografado(arquivo_buffer)
        df = tratar_c6(arquivo_pandas, hash_arquivo, nome_arquivo)
    else:
        arquivo_pandas = arquivo_buffer
        df = tratar_nu(arquivo_pandas, hash_arquivo, nome_arquivo)


#Chamando IA para classificar as compras
cliente = criar_cliente()
df_classificado = atribuir_categorias(df, cliente)

#Inserindo na planilha de trabalho
inserir_dados_xlsx(df, nome_arquivo)

insert_sql(df, nome_arquivo)
print(df.values)

