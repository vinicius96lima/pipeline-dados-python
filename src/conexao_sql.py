import pyodbc
import config

def conectar():
    conn = pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        f'SERVER={config.server};'
        f'DATABASE={config.base};'
        f'UID={config.usuario};'
        f'PWD={config.senha};'
    )
    return conn

