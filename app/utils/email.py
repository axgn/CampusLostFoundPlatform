from flask import current_app
from flask_mail import Message

from app.extensions import mail


def send_email(subject, recipients, body, html=None, sender=None):
    if not sender:
        sender = current_app.config["MAIL_DEFAULT_SENDER"]

    msg = Message(subject=subject, sender=sender, recipients=recipients)
    msg.body = body
    if html:
        msg.html = html

    try:
        mail.send(msg)
        current_app.logger.info(f"Email sent to {recipients}")
        return True
    except Exception as e:
        current_app.logger.error(f"Failed to send email: {str(e)}")
        return False
