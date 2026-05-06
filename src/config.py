import os
from dotenv import load_dotenv

load_dotenv()

server = os.getenv('SERVER')
base = os.getenv('BASE')
usuario = os.getenv('USUARIO')
senha = os.getenv('SENHA_SQL')
senha_arquivo = os.getenv('SENHA_XLSX')
senha_llm = os.getenv('GROQ_API_KEY')