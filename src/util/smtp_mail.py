from email.message import EmailMessage
import smtplib, ssl

def send_email(message):
    print('Sending email')
    smtp_server = 'soon'
    port = 587
    sender_email = "soon"
    password = "soon"
    reciever_email = sender_email

    email = EmailMessage()
    email.set_content(message)
    email['To'] = reciever_email
    email['From'] = sender_email
    email['Subject'] = 'Wings'

if __name__ == '__main__':
    print('Sending messages')


    