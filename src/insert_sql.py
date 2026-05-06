from src.conexao_sql import conectar



def insert_sql(df, nome_arquivo):
    conn = conectar()
    cursor = conn.cursor()
    cursor.fast_executemany = True

    if 'nubank' in nome_arquivo.lower():
        sql = """
           INSERT INTO NU(
           Data_de_compra,
           Descrição,
           Parcelas,
           Valor_R$,
           Hash_Arquivo,
           Mes_Referencia,
           Categoria                      
           )

           VALUES (?,?,?,?,?,?,?)
           """
    else:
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
        Mes_Referencia,
        Tipo_Cartao
        )
        
        VALUES (?,?,?,?,?,?,?,?,?,?)
        """

    cursor.executemany(sql, df.values.tolist())
    conn.commit()
    cursor.close()
    conn.close()

    return print(f'Dados inseridos com sucesso')