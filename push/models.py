from django.db import models
from django.conf import settings
from webpush.models import AbstractWebPushDevice

class WebPushDevice(AbstractWebPushDevice):
    """
    Модель устройства для Web Push уведомлений.
    Связана с пользователем.
    """
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='webpush_devices')

    def __str__(self):
        return f"PushDevice for {self.user.email}"
