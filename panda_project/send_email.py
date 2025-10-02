import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email import encoders

def sendEmail():
    sender = "wasiuadekunle73@gmail.com"
    app_password = "nsvt ojxu gdnn urnx"  # the 16-char app password from Google
    receiver = "adebayowasiu43@gmail.com"

    msg = MIMEMultipart()
    msg["From"] = sender
    msg["To"] = receiver
    msg["Subject"] = "Automated Summary Report"

    # Add body text
    body = """\
    Hello Manager,

    Please find attached the latest automated summary report.

    Best regards,  
    Your Automation Script 🤖
    """
    msg.attach(MIMEText(body, "plain"))

    with open("summary_report.xlsx", "rb") as f:
        part = MIMEBase("application", "octet-stream")
        part.set_payload(f.read())
        encoders.encode_base64(part)
        part.add_header("Content-Disposition", "attachment; filename=summary_report.xlsx")
        msg.attach(part)

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender, app_password)
        server.send_message(msg)
