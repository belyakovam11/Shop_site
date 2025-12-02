from django.urls import path
from . import views
from .views import home
urlpatterns = [
    path('', views.api_root, name='api_root'),
    path("", home, name="home"),
]

