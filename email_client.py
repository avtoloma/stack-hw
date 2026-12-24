import smtplib
import imaplib
import email
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


class EmailClient:

    def __init__(self, smtp_server, smtp_port, imap_server, imap_port, login, password):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.imap_server = imap_server
        self.imap_port = imap_port
        self.login = login
        self.password = password

    def send_email(self, recipients, subject, message):
        """Отправляет электронное письмо списку получателей."""
        msg = MIMEMultipart()
        msg['From'] = self.login
        msg['To'] = ', '.join(recipients)
        msg['Subject'] = subject
        msg.attach(MIMEText(message, 'plain'))

        with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(self.login, self.password)
            server.sendmail(self.login, recipients, msg.as_string())

    def receive_email(self, header=None, mailbox="inbox"):
        """Получает последнее письмо из указанного ящика."""
        with imaplib.IMAP4_SSL(self.imap_server, self.imap_port) as mail:
            mail.login(self.login, self.password)
            mail.list()
            mail.select(mailbox)

            criterion = f'(HEADER Subject "{header}")' if header else 'ALL'
            result, data = mail.uid('search', None, criterion)

            if not data[0]:
                raise ValueError('There are no letters with current header')

            latest_email_uid = data[0].split()[-1]
            result, data = mail.uid('fetch', latest_email_uid, '(RFC822)')
            raw_email = data[0][1]

            email_message = email.message_from_bytes(raw_email)
            return email_message


if __name__ == '__main__':
    client = EmailClient(
        smtp_server="smtp.yandex.ru",
        smtp_port=587,
        imap_server="imap.yandex.ru",
        imap_port=993,
        login="avtoloma2033@yandex.ru",
        password="qwerty"
    )
    print("EmailClient инициализирован успешно.")