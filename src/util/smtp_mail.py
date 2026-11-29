import os
import smtplib, ssl
from email.message import EmailMessage
from dotenv import load_dotenv

#Loading the env variables 
load_dotenv()

def send_email(message):
    smtp_server = os.getenv("SMTP_SERVER")
    port = int(os.getenv("SMTP_PORT"))
    sender_email = os.getenv("SENDER_EMAIL")
    reciever_email = os.getenv("RECEIVER_EMAIL")
    password = os.getenv("EMAIL_PASSWORD")

    email = EmailMessage()
    email.set_content(message)
    email["To"] = reciever_email
    email["From"] = sender_email
    email["Subject"] = "Lyrebird App"

    #Time to send emails:
    try:
        if port == 465:
            with smtplib.SMTP_SSL(smtp_server, port, context=ssl.create_default_context()) as server:
                 server.login(sender_email, password)
                 refused = server.send_message(email)
        else: #587
            with smtplib.SMTP(smtp_server, port) as server:
                server.starttls(context=ssl.create_default_context())
                server.login(sender_email, password)
                refused = server.send_message(email)

        # refused = {} means all the recievers were accepted (250)
        if not refused:
            print("OK: enviado (250)")
            return True
        print("Recusados:", refused)
        return False

    except smtplib.SMTPAuthenticationError as e:
        print("Erro de autenticacao", e.smtp_code, e.smtp_error)
    except smtplib.SMTPRecipientsRefused as e: 
        print("Destinatario recusado:", e.recipients)
    except smtplib.SMTPException as e:
        print("Erro SMTP",e )
    except Exception as e:
        print("Erro geral:", e)
    return False


if __name__ == '__main__':
    print('START')
    send_email("Lyrebird app working")
    print('DONE')


