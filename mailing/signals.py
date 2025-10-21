from django.db.models.signals import post_save
from django.dispatch import receiver
from ads.models import Ad
from .models import Notification, UserSubscription
from webpush import send_user_notification
import json


@receiver(post_save, sender=Ad)
def create_new_ad_notifications(sender, instance, created, **kwargs):
    """
    Создает уведомления подписчикам категорий при добавлении нового опубликованного объявления.
    Отправляет push-уведомления через django-webpush.
    """
    if created and instance.is_published:
        category_subscribers = UserSubscription.objects.filter(category=instance.category).select_related('user')
        message = f"Новое объявление '{instance.title}' в категории {instance.category.name}."
        for sub in category_subscribers:
            Notification.objects.create(
                recipient=sub.user,
                notif_type='ad_new',
                message=message
            )
            # Попытка отправить push-уведомление
            try:
                payload = {
                    "head": "Новое объявление",
                    "body": message
                }
                send_user_notification(user=sub.user, payload=payload, ttl=1000)
            except Exception as e:
                print(f"Ошибка при отправке push-уведомления для {sub.user.email}: {e}")
