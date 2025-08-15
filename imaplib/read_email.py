import imaplib
from email import message_from_bytes
from email.header import decode_header

login = 'teu_email@gmail.com'
senha = 'sua senha de app'

with imaplib.IMAP4_SSL("imap.gmail.com") as connet:
    connet.login(login, senha)
    connet.select('inbox')

    status, id_dados = connet.search(None, 'UNSEEN')
    if status == "OK" :
        status, dados = connet.fetch('37', '(RFC822)')
        for itens in dados:
            if (isinstance(itens, tuple)) :
                conteudo = message_from_bytes(itens[1])
                assunto, cod = decode_header(conteudo['subject'])[0]
                if (isinstance(assunto, bytes)) :
                    assunto = assunto.decode(cod or 'utf-8')
                    print(f"a mensagem : {assunto}")
                else : 
                    print("n tens mensagem")
                emissor, cod = decode_header(conteudo['From'])[0]
                if (isinstance(emissor, bytes)) :
                    emissor = emissor.decode(cod or 'utf-8')
                else :
                    print(f"o nome de quem enviou o email : {conteudo['From']}\n")
    else :
        print("n foi encontrada nenhuma sms n lida")
                    

                
