from django.apps import AppConfig

class MailingConfig(AppConfig):
    """
    Конфигурация приложения mailing.
    Здесь можно подключать сигналы и настраивать поведение при запуске.
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'mailing'

    def ready(self):
        # Импортируем сигналы чтобы они регистрировались при запуске приложения
        import mailing.signals
