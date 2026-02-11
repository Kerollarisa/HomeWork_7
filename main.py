import smtplib
import imaplib
import email
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email import message_from_bytes


class EmailClient:
    """Класс для работы с почтой через SMTP и IMAP (Gmail)."""

    def __init__(self, email_address, password,
                 smtp_server="smtp.gmail.com", smtp_port=587,
                 imap_server="imap.gmail.com", imap_port=993):
        """
        Инициализация почтового клиента.

        :param email_address: Адрес электронной почты
        :param password: Пароль приложения (для Gmail)
        :param smtp_server: SMTP сервер
        :param smtp_port: Порт SMTP
        :param imap_server: IMAP сервер
        :param imap_port: Порт IMAP (SSL)
        """
        self.email_address = email_address
        self.password = password
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.imap_server = imap_server
        self.imap_port = imap_port

    def send_email(self, subject, body, recipients, from_=None):
        """
        Отправка письма через SMTP.

        :param subject: Тема письма
        :param body: Текст письма
        :param recipients: Список получателей (email-адреса)
        :param from_: Отправитель (если не указан, используется адрес учётной записи)
        :return: True, если отправка успешна, иначе False
        """
        if from_ is None:
            from_ = self.email_address

        # Формирование письма
        msg = MIMEMultipart()
        msg['From'] = from_
        msg['To'] = ', '.join(recipients)
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain', 'utf-8'))

        try:
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.ehlo()
                server.starttls()          # шифрование
                server.ehlo()
                server.login(self.email_address, self.password)
                server.sendmail(from_, recipients, msg.as_string())
            return True
        except Exception as e:
            print(f"Ошибка отправки письма: {e}")
            return False

    def receive_latest_email(self, header=None, folder="inbox"):
        """
        Получение последнего письма из указанной папки (по умолчанию «inbox»).
        Можно фильтровать по теме (header).

        :param header: Фильтр по теме письма (если None — все письма)
        :param folder: Имя IMAP-папки
        :return: Объект email.message.Message или None в случае ошибки/отсутствия писем
        """
        try:
            with imaplib.IMAP4_SSL(self.imap_server, self.imap_port) as mail:
                mail.login(self.email_address, self.password)
                mail.select(folder)

                # Критерий поиска
                criterion = f'(HEADER Subject "{header}")' if header else 'ALL'
                result, data = mail.uid('search', None, criterion)

                if result != 'OK' or not data[0]:
                    print("Нет писем, соответствующих критерию.")
                    return None

                # UID последнего письма
                latest_uid = data[0].split()[-1]
                result, data = mail.uid('fetch', latest_uid, '(RFC822)')

                if result != 'OK':
                    print("Не удалось загрузить письмо.")
                    return None

                raw_email = data[0][1]   # тело письма в байтах
                email_message = message_from_bytes(raw_email)
                return email_message

        except Exception as e:
            print(f"Ошибка получения письма: {e}")
            return None


if __name__ == '__main__':
    # Ввод учётных данных (не хардкодим!)
    print("=== Настройка почтового клиента (Gmail) ===")
    email_addr = input("Введите ваш email: ")
    password = input("Введите пароль приложения: ")

    # Создание экземпляра клиента
    client = EmailClient(email_addr, password)

    # === Демонстрация отправки письма ===
    print("\n--- Отправка тестового письма ---")
    subject = input("Тема письма (Enter для пропуска): ") or "Тест"
    body = input("Текст письма (Enter для пропуска): ") or "Привет! Это тестовое сообщение."
    recipients = input("Получатели (через запятую): ").split(',')
    recipients = [r.strip() for r in recipients if r.strip()]

    if recipients:
        if client.send_email(subject, body, recipients):
            print("✓ Письмо успешно отправлено")
        else:
            print("✗ Отправка не удалась")
    else:
        print("Отправка пропущена (нет получателей)")

    # === Демонстрация получения письма ===
    print("\n--- Получение последнего письма ---")
    header_filter = input("Фильтр по теме (Enter для всех писем): ") or None
    email_msg = client.receive_latest_email(header=header_filter)

    if email_msg:
        print(f"От: {email_msg['From']}")
        print(f"Тема: {email_msg['Subject']}")
        # Простейшее извлечение текста (для демонстрации)
        if email_msg.is_multipart():
            for part in email_msg.walk():
                if part.get_content_type() == "text/plain":
                    payload = part.get_payload(decode=True)
                    print(f"Тело: {payload.decode('utf-8', errors='ignore')[:200]}...")
                    break
        else:
            payload = email_msg.get_payload(decode=True)
            print(f"Тело: {payload.decode('utf-8', errors='ignore')[:200]}...")
    else:
        print("Не удалось получить письмо.")