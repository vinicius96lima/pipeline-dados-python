import pyodbc
print(pyodbc.drivers())

def conectar():
    server = r"MSI\SQLEXPRESS"
    base = "FATURA_C6"
    usuario="test"
    senha="cpa1234"
    conn = pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        f'SERVER={server};'
        f'DATABASE={base};'
        f'UID={usuario};'
        f'PWD={senha};'
    )
    return conn

print('conexao criada com sucesso')

