from openpyxl import load_workbook


planilha_destino_c6 = r'C:\Users\Vinic\Desktop\Project_Outlook_Anexo\C6 projeto.xlsm'
planilha_destino_nu = r'C:\Users\Vinic\Desktop\Project_Outlook_Anexo\nu projeto.xlsm'


def inserir_dados_xlsx(df, nome_arquivo):
    if 'nubank' in nome_arquivo.lower():
        print(nome_arquivo)
        wb = load_workbook(planilha_destino_nu, keep_vba=True)
        mes_ref = df["Mes_Referencia"].iloc[0]

        if mes_ref not in wb.sheetnames:
            print(f"aba {mes_ref} não encontrada, abas disponíveis: {wb.sheetnames}")
            return

        ws = wb[mes_ref]
        print(ws)

        nome_tabela = list(ws.tables.keys())[0]
        tabela = ws.tables[nome_tabela]
        proxima_linha = 5
        for row in ws.iter_rows(min_row=5):
            if all(cell.value is None for cell in row):
                proxima_linha = row[0].row
                break

        for _, row in df.iterrows():
            ws.cell(row=proxima_linha, column=1, value=row['Data de compra'])
            ws.cell(row=proxima_linha, column=2, value=row['Descrição'])
            ws.cell(row=proxima_linha, column=3, value=row['Categoria'])
            ws.cell(row=proxima_linha, column=4, value=row['Parcelas'])
            ws.cell(row=proxima_linha, column=6, value=row['Valor']).number_format = 'R$ #,##0.00'
            proxima_linha += 1

        #Atualiza o intervalo da tabela
        ultima_linha = proxima_linha -1
        ref_atual = tabela.ref
        col_inicio = ref_atual.split(":")[0][0]
        col_fim = ref_atual.split(":")[1][0]     # ex: "F"
        tabela.ref = f"{col_inicio}4:{col_fim}{ultima_linha}"  # atualiza o range
        print("Tabela atualizada para:", tabela.ref)

        wb.save(planilha_destino_nu)
    else:
        wb = load_workbook(planilha_destino_c6, keep_vba=True)
        mes_ref = df["Mes_Referencia"].iloc[0]
        if mes_ref not in wb.sheetnames:
            print(f"aba {mes_ref} não encontrada, abas disponíveis: {wb.sheetnames}")
            return

        ws = wb[mes_ref]
        print(ws)

        nome_tabela = list(ws.tables.keys())[0]
        tabela = ws.tables[nome_tabela]
        proxima_linha = 5
        for row in ws.iter_rows(min_row=5):
            if all(cell.value is None for cell in row):
                proxima_linha = row[0].row
                break

        for _, row in df.iterrows():
            ws.cell(row=proxima_linha, column=1, value=row['Data de compra'])
            ws.cell(row=proxima_linha, column=2, value=row['Descrição'])
            ws.cell(row=proxima_linha, column=3, value=row['Tipo Cartão'])
            ws.cell(row=proxima_linha, column=4, value=row['Categoria'])

            ws.cell(row=proxima_linha, column=5, value=row['Parcelas'])
            ws.cell(row=proxima_linha, column=7, value=row['Valor']).number_format = 'R$ #,##0.00'
            proxima_linha += 1

        # Atualiza o intervalo da tabela
        ultima_linha = proxima_linha - 1
        ref_atual = tabela.ref
        col_inicio = ref_atual.split(":")[0][0]
        col_fim = ref_atual.split(":")[1][0]  # ex: "F"
        tabela.ref = f"{col_inicio}4:{col_fim}{ultima_linha}"  # atualiza o range
        print("Tabela atualizada para:", tabela.ref)

        wb.save(planilha_destino_c6)


