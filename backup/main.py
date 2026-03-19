from datetime import datetime
import os
import msoffcrypto
import pandas as pd
import hashlib
from io import BytesIO
from Conexao_SQL import conectar
from Conexao_Outlook import conexao_outlook


hoje = datetime.today().date()
anexos_outlook = r"C:\Users\Vinic\Desktop\Project_Outlook_Anexo"
os.makedirs(anexos_outlook, exist_ok=True)


for msg in conexao_outlook():
    try:
        remetente = msg.SenderEmailAddress
        if remetente.lower() == "no-reply@c6bank.com.br" \
        and msg.Attachments.Count > 0\
        and msg.ReceivedTime.date() == hoje:
            print("Remetente", remetente)
            print("Anexo encontrado", msg.Subject)
            for anexos in msg.Attachments:
                nome_arquivo = anexos.FileName
                caminho_completo = os.path.join(anexos_outlook, nome_arquivo)
                anexos.SaveAsFile(caminho_completo)
                print("Arquivo salvo", caminho_completo)
    except Exception as e:
        print("Erro encontradoo", e)


#Acessando o arquivo xlsx

senha = '431789'
def open_excel_discriptografado(caminho_completo):
    with open(caminho_completo, "rb") as f:
        #Crie um objeto OfficeFile para lidar com arquivos com senhas
        arquivo = msoffcrypto.OfficeFile(f)
        arquivo.load_key(password=senha)
        #Criamos um falso arquivo na memória para que não fique disponível, apensa sirva para fazer a leitura
        arquivo_descriptografado = BytesIO()
        arquivo.decrypt(arquivo_descriptografado)
        print("Arquivo descriptografado com sucesso")
        return arquivo_descriptografado

def gerar_hash_arquivo(caminho_completo):
    novo_arquivo_descriptografado = open_excel_discriptografado(caminho_completo)
    arquivo_bytes = novo_arquivo_descriptografado.getvalue()
    return hashlib.md5(arquivo_bytes).hexdigest()


hash_arquivo = gerar_hash_arquivo(caminho_completo)
print("Hash", hash_arquivo)

arquivo_pandas = open_excel_discriptografado(caminho_completo)
df = pd.read_excel(arquivo_pandas, skiprows=1)
print(df.columns)

df["Hash_Arquivo"] = hash_arquivo
print(df["Hash_Arquivo"])


#Manipulamso o dataframe em listas para conseguir selecionar o que é necessário
cols = list(df.columns)
cols_filtradas = cols[:-4] + [cols[-2], cols[-1]]
df = df[cols_filtradas]

#Conversao de Colunas para SQL
df["Valor (em R$)"] = (
    df["Valor (em R$)"]
    .replace(r"[R$\s\.]", "", regex=True)
    .astype(float)
)

df["Data de compra"] = pd.to_datetime(df["Data de compra"],
                                      dayfirst=True,
                                      errors="coerce")

df["Final do Cartão"] = pd.to_numeric(df["Final do Cartão"],
                                      errors="coerce")
#print(df.columns)


conn = conectar()
cursor = conn.cursor()

cursor.execute(
    "SELECT COUNT(*) FROM C6 WHERE Hash_Arquivo =?",  hash_arquivo
)

if cursor.fetchone()[0] > 0:
    print("Arquivo já inserido, ignore a inserção")
else:
    cursor.fast_executemany = True

    sql = """
    INSERT INTO C6(
    Data_de_compra,
    Nome_Cartão,
    Final_Cartão,
    Categoria,
    Descrição,
    Parcela,
    Valor_R$,
    Hash_Arquivo
    )
    
    VALUES (?,?,?,?,?,?,?,?)
    """

    cursor.executemany(sql, df.values.tolist())
    conn.commit()
    cursor.close()
    conn.close()

    print(f'Dados inseridos com sucesso')






