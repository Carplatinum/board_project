from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Category, UserSubscription, Notification, AdminBroadcast
from .serializers import CategorySerializer, UserSubscriptionSerializer, NotificationSerializer, AdminBroadcastSerializer
from django.utils import timezone

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class UserSubscriptionViewSet(viewsets.ModelViewSet):
    serializer_class = UserSubscriptionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return UserSubscription.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class NotificationViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(recipient=self.request.user).order_by('-created_at')

    @action(detail=True, methods=['post'])
    def mark_read(self, request, pk=None):
        notification = self.get_object()
        notification.read = True
        notification.save()
        return Response({'status': 'marked as read'})

class AdminBroadcastViewSet(viewsets.ModelViewSet):
    queryset = AdminBroadcast.objects.all()
    serializer_class = AdminBroadcastSerializer
    permission_classes = [permissions.IsAdminUser]

    def perform_create(self, serializer):
        broadcast = serializer.save()
        # Здесь можно реализовать отправку email всем получателям
        broadcast.sent_at = timezone.now()
        broadcast.save()
