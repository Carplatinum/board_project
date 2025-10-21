from django.contrib import admin
from .models import Ad

@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    """
    Админка для управления объявлениями.
    Отображает поля, позволяет фильтровать по дате и статусу публикации.
    """
    list_display = ('title', 'owner', 'price', 'is_published', 'created_at')
    list_filter = ('is_published', 'created_at')
    search_fields = ('title', 'description', 'owner__email')
