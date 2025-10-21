from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import CategoryViewSet, UserSubscriptionViewSet, NotificationViewSet, AdminBroadcastViewSet

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'subscriptions', UserSubscriptionViewSet)
router.register(r'notifications', NotificationViewSet, basename='notifications')
router.register(r'admin-broadcasts', AdminBroadcastViewSet, basename='admin-broadcasts')

urlpatterns = [
    path('', include(router.urls))
]
