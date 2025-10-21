from rest_framework import serializers
from .models import WebPushDevice

class WebPushDeviceSerializer(serializers.ModelSerializer):
    """
    Сериализатор модели WebPushDevice для регистрации push-подписок.
    """
    class Meta:
        model = WebPushDevice
        fields = ['id', 'user', 'endpoint', 'p256dh', 'auth']
        read_only_fields = ['id', 'user']
