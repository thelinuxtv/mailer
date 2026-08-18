import smtplib
from email.message import EmailMessage

def send_mail(to, subject, body):
    sender = "your_name@gmail.com" # input you mail account name example: john123@gmail.com
    app_password = " "             #input your google or any mail account app password which 16 digit

    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender, app_password)
        smtp.send_message(msg)

send_mail(
    " ",       # Input the reciever mail address example peter123@gmail.com
    " ",       # input your own subject
    """ """    # Compose your message body
)
