from rest_framework import serializers
from .models import Category, UserSubscription, Notification, AdminBroadcast

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class UserSubscriptionSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all(), source='category', write_only=True)

    class Meta:
        model = UserSubscription
        fields = ['id', 'user', 'category', 'category_id']

    def create(self, validated_data):
        user = self.context['request'].user
        return UserSubscription.objects.create(user=user, **validated_data)

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['id', 'notif_type', 'message', 'created_at', 'read']

class AdminBroadcastSerializer(serializers.ModelSerializer):
    recipients = serializers.PrimaryKeyRelatedField(queryset=settings.AUTH_USER_MODEL.objects.all(), many=True)

    class Meta:
        model = AdminBroadcast
        fields = ['id', 'subject', 'message', 'created_at', 'sent_at', 'recipients']
