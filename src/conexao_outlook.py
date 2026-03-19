import win32com.client




def conexao_outlook():
    outlook = win32com.client.Dispatch("Outlook.Application")
    namespace = outlook.GetNamespace("MAPI")

    inbox = namespace.GetDefaultFolder(6)
    print("Conectado ao Outlook")
    print("Nome da pasta:", inbox.Name)

    messages = inbox.Items
    print('messagens', messages.count)
    return messages