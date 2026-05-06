from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
import os
import msoffcrypto
import hashlib
from io import BytesIO
from src.conexao_outlook import conexao_outlook
import config

hoje = datetime.now()
inicio_semana = hoje - timedelta(days=hoje.weekday())
fim_semana = inicio_semana + timedelta(days=6)

anexos_outlook = r"C:\Users\Vinic\Desktop\Project_Outlook_Anexo"
os.makedirs(anexos_outlook, exist_ok=True)
meses_pt = {
    "January": "Janeiro",
    "February": "Fevereiro",
    "March": "Março",
    "April": "Abril",
    "May": "Maio",
    "June": "Junho",
    "July": "Julho",
    "August": "Agosto",
    "September": "Setembro",
    "October": "Outubro",
    "November": "Novembro",
    "December": "Dezembro"
}


def verificacao_email():
    nome_arquivo = None
    email_escolhido = None
    data_mais_recente = None

    for msg in conexao_outlook():
        try:
            assunto = msg.Subject.lower()
            data_email = msg.ReceivedTime
            if "fatura" in assunto\
                and inicio_semana.date() <= data_email.date() <= fim_semana.date()\
                and msg.Attachments.Count > 0:
                if data_mais_recente is None or data_email > data_mais_recente:
                    data_mais_recente = data_email
                    email_escolhido = msg
        except Exception as e:
            print(f' Erro encontrado: {e}')

    try:
        if email_escolhido:
            msg_recuperado = email_escolhido
            data_email = msg_recuperado.ReceivedTime
            data_referecia = data_email + relativedelta(months=1)
            for anexos in msg_recuperado.Attachments:
                nome_original = anexos.FileName
                if not nome_original.lower().endswith(('.csv', '.xls', '.xlsx')):
                    continue

                anexo_bytes = anexos.PropertyAccessor.GetProperty(
                "http://schemas.microsoft.com/mapi/proptag/0x37010102"
            )
                #Gerando os bytes do arquivo
                buffer = BytesIO(anexo_bytes)

                mes_en = data_referecia.strftime("%B")
                mes_pt = meses_pt[mes_en]
                ano = str(data_email.year)[-2:]
                nome_banco = msg_recuperado.SenderName.split()[0]
                nome_arquivo = f'Fatura {nome_banco} {mes_pt} {ano}'

            return buffer, nome_arquivo
    except Exception as e:
        print("Erro encontrado", e)
    return None, None

def gerar_hash_arquivo(buffer, nome_arquivo):
    if "nubank" in nome_arquivo.lower():
        buffer.seek(0)
        arquivo_bytes = buffer.getvalue()
    else:
        novo_arquivo_descriptografado = open_excel_discriptografado(buffer)
        arquivo_bytes = novo_arquivo_descriptografado.getvalue()
    return hashlib.md5(arquivo_bytes).hexdigest()


def open_excel_discriptografado(buffer):
    buffer.seek(0)

    #Crie um objeto OfficeFile para lidar com arquivos com senhas
    arquivo = msoffcrypto.OfficeFile(buffer)
    arquivo.load_key(password=config.senha_arquivo)

    #Criamos um falso arquivo na memória para que não fique disponível, apensa sirva para fazer a leitura
    arquivo_descriptografado = BytesIO()
    arquivo.decrypt(arquivo_descriptografado)
    arquivo_descriptografado.seek(0)
    return arquivo_descriptografado















