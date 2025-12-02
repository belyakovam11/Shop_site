from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    return HttpResponse("Главная Django работает!")

urlpatterns = [
    path('', home),  # ← добавили
    path('api/', include('api.urls')),
    path('admin/', admin.site.urls),
    #path("", include("api.urls")),
]
