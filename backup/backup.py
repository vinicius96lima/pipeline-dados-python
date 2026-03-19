#Pedimos para que a leitura ocorra pulando a primeira linha por ela se tratar de um título no caso do C6
df = pd.read_excel(gerar_hash(), skiprows=1)
print(df.columns)

#Manipulamso o dataframe em listas para conseguir selecionar o que é necessário
cols = list(df.columns)
cols_filtradas = cols[:-3] + [cols[-1]]
df = df[cols_filtradas]



#print(df.dtypes)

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
Valor_R$
)

VALUES (?,?,?,?,?,?,?)
"""

cursor.executemany(sql, df.values.tolist())
conn.commit()
cursor.close()
conn.close()

print(f'Dados inseridos com sucesso')



