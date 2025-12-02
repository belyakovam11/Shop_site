from django.apps import AppConfig


class ApiConfig(AppConfig):
    # Указываем тип авто-поля по умолчанию для моделей
    default_auto_field = 'django.db.models.BigAutoField'

    # Имя Django-приложения (должно совпадать с папкой)
    name = 'api'
