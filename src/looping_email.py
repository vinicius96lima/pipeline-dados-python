from src.main import *
import time
import pandas as pd
from src.insert_sql import insert_sql

while True:
    try:
        print("Verificando E-mails")
        caminho_arquivo, nome_arquivo = verificacao_email()
        print("E-mail encontrado")
        if caminho_arquivo:
            hash_arquivo = gerar_hash_arquivo(caminho_arquivo)
            print("Hash", hash_arquivo)
            arquivo_pandas = open_excel_discriptografado(caminho_arquivo)
            print("Arquivo descriptografado com sucesso")
            df = pd.read_excel(arquivo_pandas, skiprows=1)
            print(df.columns)
            # Manipulamso o dataframe em listas para conseguir selecionar o que é necessário
            cols = list(df.columns)
            cols_filtradas = cols[:-4] + [cols[-2], cols[-1]]
            df = df[cols_filtradas]
            #Tratando as colunas
            df["Hash_Arquivo"] = hash_arquivo
            print(df["Hash_Arquivo"])
            df["Valor (em R$)"] = (
                df["Valor (em R$)"]
                .replace(r"[R$\s\.]", "", regex=True)
                .astype(float)
            )
            mes_ref = os.path.splitext(nome_arquivo)[0]
            mes = mes_ref.split("_")[2]
            df["Mes_Referencia"] = mes


            df["Data de compra"] = pd.to_datetime(df["Data de compra"],
                                                  dayfirst=True,
                                                  errors="coerce")

            df["Final do Cartão"] = pd.to_numeric(df["Final do Cartão"],
                                                  errors="coerce")
            insert_sql(df)
            #print(df.values)


        else:
            print("Nenhum Arquivo encontrado hoje")
    except Exception as e:
        print("Erro", e)

    time.sleep(2592000)
