from django.shortcuts import render

# Create your views here.
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.shortcuts import render
from .models import Product

@api_view(['GET'])
def api_root(request):
    return Response({"message": "API работает!"})


def home(request):
    top_products = Product.objects.order_by('-created_at')[:8]  # топ 8 товаров
    return render(request, "home.html", {"products": top_products})
