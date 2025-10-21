from rest_framework import serializers
from .models import Ad

class AdSerializer(serializers.ModelSerializer):
    """
    Сериализатор для модели объявления.
    Возвращает данные объявления с email владельца.
    """
    owner = serializers.ReadOnlyField(source='owner.email')

    class Meta:
        model = Ad
        fields = ['id', 'owner', 'title', 'description', 'price', 'created_at', 'updated_at', 'is_published']
