from celery import shared_task
from django.core.mail import send_mail
from users.models import CustomUser

@shared_task
def send_email_task(subject, message, recipient_list):
    """Асинхронная отправка email"""
    send_mail(subject, message, 'noreply@example.com', recipient_list)

@shared_task
def send_registration_confirmation_email(user_id):
    """Отправка письма подтверждения регистрации пользователю"""
    user = CustomUser.objects.get(id=user_id)
    subject = 'Подтверждение регистрации'
    message = 'Спасибо за регистрацию на нашем сайте.'
    send_mail(subject, message, 'noreply@example.com', [user.email])

@shared_task
def send_password_reset_email(user_id, reset_link):
    """Отправка письма для восстановления пароля"""
    user = CustomUser.objects.get(id=user_id)
    subject = 'Восстановление пароля'
    message = f'Перейдите по ссылке для сброса пароля: {reset_link}'
    send_mail(subject, message, 'noreply@example.com', [user.email])
