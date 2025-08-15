import smtplib
from email.message import EmailMessage
import mimetypes

#valores
anexo = 'senha.txt'
emissor = 'emailque vai enviar.com'
receptor = 'o email q vai receber @gmail.com'
assunto = 'ja consegui aprender smtplib'
sms = """
oi  este é um test de mensagem , criador @tonyxp4 ,
hum dia vamos vencer 
"""
senha = "sua senha de app"

#montar
msg = EmailMessage()
msg['From'] = emissor
msg['To'] = receptor
msg['Subject'] = assunto
msg.set_content(sms)

#types of file
mime_types, minisubtype = mimetypes.guess_type(anexo)[0].split('/')

with open(anexo, 'rb') as file:
    msg.add_attachment(file.read(),
                        maintype= mime_types,
                        subtype=minisubtype,
                        filename= "senha.txt") 

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as email:
    email.login(emissor,senha)
    email.send_message(msg)
print('feito xp4') 
