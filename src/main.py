from datetime import datetime
import os
import msoffcrypto
import hashlib
from io import BytesIO
from src.conexao_outlook import conexao_outlook


hoje = datetime.today().date()
anexos_outlook = #Diretório onde vamos salvar o arquivo
os.makedirs(anexos_outlook, exist_ok=True)


def verificacao_email():
    for msg in conexao_outlook():
        try:

            remetente = msg.SenderEmailAddress
            if remetente.lower() == "Assunto do qual estamos buscando" \
            and msg.Attachments.Count > 0\
            and msg.ReceivedTime.date() == hoje:
                print("Remetente", remetente)
                print("Anexo encontrado", msg.Subject)
                for anexos in msg.Attachments:
                    data_email = msg.ReceivedTime
                    nome_original = anexos.FileName
                    extensao = os.path.splitext(nome_original)[1]
                    nome_arquivo = f'Fatura_{data_email.year}_{data_email.strftime("%B")}{extensao}'
                    caminho_completo = os.path.join(anexos_outlook, nome_arquivo)
                    anexos.SaveAsFile(caminho_completo)
                    print("Arquivo salvo", caminho_completo)
                    return caminho_completo, nome_arquivo
        except Exception as e:
            print("Erro encontradoo", e)
    return None

#Acessando o arquivo xlsx
caminho_arquivo = verificacao_email()
def gerar_hash_arquivo(caminho_completo):
    novo_arquivo_descriptografado = open_excel_discriptografado(caminho_completo)
    arquivo_bytes = novo_arquivo_descriptografado.getvalue()
    return hashlib.md5(arquivo_bytes).hexdigest()


def open_excel_discriptografado(caminho_arquivo):
    with open(caminho_arquivo, "rb") as f:
        #Crie um objeto OfficeFile para lidar com arquivos com senhas
        arquivo = msoffcrypto.OfficeFile(f)
        senha = 'Senha necessária para abrir o arquivo'
        arquivo.load_key(password=senha)
        #Criamos um falso arquivo na memória para que não fique disponível, apensa sirva para fazer a leitura
        arquivo_descriptografado = BytesIO()
        arquivo.decrypt(arquivo_descriptografado)
        print("Arquivo descriptografado com sucesso")
    arquivo_descriptografado.seek(0)
    return arquivo_descriptografado















