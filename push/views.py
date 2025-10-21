from rest_framework import viewsets, permissions
from rest_framework.response import Response
from webpush.models import WebPushDevice
from rest_framework.decorators import action

class WebPushDeviceViewSet(viewsets.ModelViewSet):
    """
    ViewSet для управления подписками на WebPush.
    """
    serializer_class = None  # можно использовать сериализатор, если нужно
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return WebPushDevice.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['post'])
    def subscribe(self, request):
        """
        Получаем подписку от браузера и сохраняем устройство.
        """
        endpoint = request.data.get('endpoint')
        keys = request.data.get('keys', {})
        if endpoint is None:
            return Response({"error": "Endpoint required"}, status=400)

        device, created = WebPushDevice.objects.get_or_create(
            user=request.user,
            endpoint=endpoint,
            defaults={
                'p256dh': keys.get('p256dh'),
                'auth': keys.get('auth')
            }
        )
        if not created:
            device.p256dh = keys.get('p256dh')
            device.auth = keys.get('auth')
            device.save()
        return Response({"status": "subscribed"})
