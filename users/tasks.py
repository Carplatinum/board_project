from celery import shared_task
from django.core.mail import send_mail
from users.models import CustomUser

@shared_task
def send_registration_confirmation_email(user_id):
    """Асинхронная отправка письма подтверждения регистрации"""
    user = CustomUser.objects.get(id=user_id)
    subject = 'Подтверждение регистрации'
    message = 'Добро пожаловать! Спасибо за регистрацию.'
    send_mail(subject, message, 'noreply@example.com', [user.email])

@shared_task
def update_user_profile(user_id, data):
    """Обновление профиля пользователя"""
    user = CustomUser.objects.get(id=user_id)
    for field, value in data.items():
        setattr(user, field, value)
    user.save()
