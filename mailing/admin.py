from django.contrib import admin
from .models import Category, UserSubscription, Notification, AdminBroadcast

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Админка для категорий объявлений."""
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(UserSubscription)
class UserSubscriptionAdmin(admin.ModelAdmin):
    """Админка для подписок пользователей на категории."""
    list_display = ('user', 'category')
    list_filter = ('category',)
    search_fields = ('user__email',)

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    """Админка для уведомлений пользователей."""
    list_display = ('recipient', 'notif_type', 'created_at', 'read')
    list_filter = ('notif_type', 'read')
    search_fields = ('recipient__email', 'message')
    readonly_fields = ('created_at',)

@admin.register(AdminBroadcast)
class AdminBroadcastAdmin(admin.ModelAdmin):
    """Админка для массовых рассылок администраторов."""
    list_display = ('subject', 'created_at', 'sent_at')
    readonly_fields = ('created_at', 'sent_at')
    filter_horizontal = ('recipients',)
