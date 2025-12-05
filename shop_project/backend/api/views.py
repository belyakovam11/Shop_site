from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from .models import User, Category, Product, Order, OrderItem, Favorite
from .serializers import (
    UserSerializer, CategorySerializer, ProductSerializer,
    OrderSerializer, OrderItemSerializer, FavoriteSerializer
)
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth import get_user_model


# API Root
@api_view(['GET'])
@permission_classes([AllowAny])
def api_root(request):
    return Response({
        "message": "Добро пожаловать в магазин!",
        "endpoints": {
            "home": "/api/home/",
            "products": "/api/products/",
            "categories": "/api/categories/",
            "register": "/api/register/",
            "login": "/api/login/",
            "profile": "/api/profile/",
            "cart": "/api/cart/",
        }
    })


# Home view for top products
@api_view(['GET'])
@permission_classes([AllowAny])
def home(request):
    top_products = Product.objects.order_by('-created_at')[:8]
    serializer = ProductSerializer(top_products, many=True, context={'request': request})
    return Response(serializer.data)


# Регистрация пользователя
class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            # Создаем токен для автоматического входа
            token, created = Token.objects.get_or_create(user=user)
            return Response({
                'user': UserSerializer(user).data,
                'token': token.key,
                'message': 'Регистрация успешна!'
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Вход пользователя
class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username, password=password)
        if user:
            token, created = Token.objects.get_or_create(user=user)
            return Response({
                'user': UserSerializer(user).data,
                'token': token.key,
                'message': 'Вход выполнен успешно'
            })
        return Response(
            {'error': 'Неверные учетные данные'},
            status=status.HTTP_400_BAD_REQUEST
        )


# Профиль пользователя
class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)

    def put(self, request):
        serializer = UserSerializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Корзина/заказы
class CartView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Получаем активный заказ (статус NEW)
        cart = Order.objects.filter(user=request.user, status='NEW').first()
        if cart:
            serializer = OrderSerializer(cart, context={'request': request})
            return Response(serializer.data)
        return Response({'message': 'Корзина пуста'})

    def post(self, request):
        # Добавление товара в корзину
        product_id = request.data.get('product_id')
        quantity = request.data.get('quantity', 1)

        product = get_object_or_404(Product, id=product_id)

        # Получаем или создаем корзину
        cart, created = Order.objects.get_or_create(
            user=request.user,
            status='NEW',
            defaults={'status': 'NEW'}
        )

        # Добавляем товар в корзину
        order_item, created = OrderItem.objects.get_or_create(
            order=cart,
            product=product,
            defaults={'quantity': quantity}
        )

        if not created:
            order_item.quantity += quantity
            order_item.save()

        serializer = OrderSerializer(cart, context={'request': request})
        return Response(serializer.data)

    def put(self, request):
        # Обновление количества товара
        item_id = request.data.get('item_id')
        quantity = request.data.get('quantity')

        order_item = get_object_or_404(OrderItem, id=item_id, order__user=request.user)
        order_item.quantity = quantity
        order_item.save()

        cart = order_item.order
        serializer = OrderSerializer(cart, context={'request': request})
        return Response(serializer.data)

    def delete(self, request):
        # Удаление товара из корзины
        item_id = request.data.get('item_id')
        order_item = get_object_or_404(OrderItem, id=item_id, order__user=request.user)
        cart = order_item.order
        order_item.delete()

        serializer = OrderSerializer(cart, context={'request': request})
        return Response(serializer.data)


# Оформление заказа
class CheckoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        cart = Order.objects.filter(user=request.user, status='NEW').first()
        if not cart or not cart.items.exists():
            return Response(
                {'error': 'Корзина пуста'},
                status=status.HTTP_400_BAD_REQUEST
            )

        cart.status = 'PROCESSING'
        cart.save()

        serializer = OrderSerializer(cart, context={'request': request})
        return Response({
            'order': serializer.data,
            'message': f'Заказ успешно оформлен! Номер заказа: {cart.id}'
        })


# ViewSets
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['GET'])
    def me(self, request):
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]

    @action(detail=False, methods=['GET'])
    def top(self, request):
        top_products = self.get_queryset().order_by('-created_at')[:8]
        serializer = self.get_serializer(top_products, many=True)
        return Response(serializer.data)


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Пользователи видят только свои заказы, админы видят все
        user = self.request.user
        if user.is_staff:
            return Order.objects.all()
        return Order.objects.filter(user=user)

    def perform_create(self, serializer):
        # При создании заказа автоматически устанавливаем текущего пользователя
        serializer.save(user=self.request.user)


class FavoriteViewSet(viewsets.ModelViewSet):
    serializer_class = FavoriteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Favorite.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['GET'])
    def my_favorites(self, request):
        favorites = self.get_queryset()
        serializer = self.get_serializer(favorites, many=True)
        return Response(serializer.data)