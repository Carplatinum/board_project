from django.db import models
from django.conf import settings

class Category(models.Model):
    """
    Категория объявлений для подписки пользователей.
    """
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class UserSubscription(models.Model):
    """
    Подписка пользователя на категории объявлений.
    """
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='subscriptions')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subscribers')

    class Meta:
        unique_together = ('user', 'category')

    def __str__(self):
        return f"{self.user.email} -> {self.category.name}"


class Notification(models.Model):
    """
    Уведомление пользователю.
    Типы: новое объявление или админская рассылка.
    """
    NOTIF_TYPE_CHOICES = [
        ('ad_new', 'New Ad'),
        ('admin_broadcast', 'Admin Broadcast'),
    ]

    recipient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    notif_type = models.CharField(max_length=20, choices=NOTIF_TYPE_CHOICES)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)

    def __str__(self):
        return f"Notification to {self.recipient.email} - {self.get_notif_type_display()}"


class AdminBroadcast(models.Model):
    """
    Модель массовой рассылки от админа.
    """
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    sent_at = models.DateTimeField(null=True, blank=True)
    recipients = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='broadcasts')

    def __str__(self):
        return self.subject
