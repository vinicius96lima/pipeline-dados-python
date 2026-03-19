from src.conexao_sql import conectar



def insert_sql(df):

    conn = conectar()
    cursor = conn.cursor()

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
    Hash_Arquivo,
    Mes_Referencia
    )
    
    VALUES (?,?,?,?,?,?,?,?,?)
    """

    cursor.executemany(sql, df.values.tolist())
    conn.commit()
    cursor.close()
    conn.close()

    return print(f'Dados inseridos com sucesso')