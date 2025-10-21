from django.urls import path, include
from rest_framework.routers import DefaultRouter
from users.views import UserViewSet
from push.views import WebPushDeviceViewSet  # Импорт из push приложения

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'webpush-devices', WebPushDeviceViewSet, basename='webpushdevice')

urlpatterns = [
    path('', include(router.urls)),
    path('webpush/', include('webpush.urls')),  # URLs для django-webpush
]
