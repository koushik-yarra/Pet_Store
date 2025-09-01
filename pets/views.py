from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.views.generic import TemplateView
from django.utils import timezone
from .models import Pet, PetCategory, Cart, CartItem, Order
from .serializers import (
    PetSerializer, PetCategorySerializer, CartSerializer, 
    CartItemSerializer, OrderSerializer, UserSerializer
)
import json

def test_view(request):
    """Simple test view to verify the app is working"""
    return JsonResponse({'message': 'PetStore is working!', 'status': 'success'})

def simple_home(request):
    """Simple home view for testing"""
    context = {
        'current_time': timezone.now(),
        'categories': PetCategory.objects.all(),
        'pets': Pet.objects.filter(is_available=True)[:6]
    }
    return render(request, 'pets/simple_home.html', context)

class HomeView(TemplateView):
    template_name = 'pets/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = PetCategory.objects.all()
        context['pets'] = Pet.objects.filter(is_available=True)[:6]
        return context

class PetCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PetCategory.objects.all()
    serializer_class = PetCategorySerializer
    permission_classes = [permissions.AllowAny]

class PetViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Pet.objects.filter(is_available=True)
    serializer_class = PetSerializer
    permission_classes = [permissions.AllowAny]
    
    def get_queryset(self):
        queryset = Pet.objects.filter(is_available=True)
        category = self.request.query_params.get('category', None)
        if category:
            queryset = queryset.filter(category__name__iexact=category)
        return queryset

class CartViewSet(viewsets.ModelViewSet):
    serializer_class = CartSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)
    
    @action(detail=False, methods=['get'])
    def my_cart(self, request):
        cart, created = Cart.objects.get_or_create(user=request.user)
        serializer = self.get_serializer(cart)
        return Response(serializer.data)
    
    @action(detail=False, methods=['post'])
    def add_item(self, request):
        pet_id = request.data.get('pet_id')
        quantity = int(request.data.get('quantity', 1))
        
        try:
            pet = Pet.objects.get(id=pet_id, is_available=True)
            cart, created = Cart.objects.get_or_create(user=request.user)
            
            cart_item, created = CartItem.objects.get_or_create(
                cart=cart, pet=pet,
                defaults={'quantity': quantity}
            )
            
            if not created:
                cart_item.quantity += quantity
                cart_item.save()
            
            serializer = self.get_serializer(cart)
            return Response(serializer.data)
        except Pet.DoesNotExist:
            return Response(
                {'error': 'Pet not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=False, methods=['post'])
    def remove_item(self, request):
        item_id = request.data.get('item_id')
        
        try:
            cart_item = CartItem.objects.get(
                id=item_id, 
                cart__user=request.user
            )
            cart_item.delete()
            
            cart = Cart.objects.get(user=request.user)
            serializer = self.get_serializer(cart)
            return Response(serializer.data)
        except CartItem.DoesNotExist:
            return Response(
                {'error': 'Cart item not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )

class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)
    
    def create(self, request, *args, **kwargs):
        cart_id = request.data.get('cart_id')
        shipping_address = request.data.get('shipping_address')
        payment_method = request.data.get('payment_method')
        
        try:
            cart = Cart.objects.get(id=cart_id, user=request.user)
            
            order = Order.objects.create(
                user=request.user,
                cart=cart,
                total_amount=cart.total_price,
                shipping_address=shipping_address,
                payment_method=payment_method
            )
            
            # Clear the cart after order creation
            cart.delete()
            
            serializer = self.get_serializer(order)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Cart.DoesNotExist:
            return Response(
                {'error': 'Cart not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )

class AuthView(APIView):
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        data = json.loads(request.body)
        action = data.get('action')
        
        if action == 'login':
            username = data.get('username')
            password = data.get('password')
            user = authenticate(username=username, password=password)
            
            if user:
                login(request, user)
                serializer = UserSerializer(user)
                return Response(serializer.data)
            else:
                return Response(
                    {'error': 'Invalid credentials'}, 
                    status=status.HTTP_401_UNAUTHORIZED
                )
        
        elif action == 'logout':
            logout(request)
            return Response({'message': 'Logged out successfully'})
        
        return Response(
            {'error': 'Invalid action'}, 
            status=status.HTTP_400_BAD_REQUEST
        )

def explore_pets(request):
    categories = PetCategory.objects.all()
    return render(request, 'pets/explore.html', {'categories': categories})

def category_pets(request, category_name):
    category = get_object_or_404(PetCategory, name__iexact=category_name)
    pets = Pet.objects.filter(category=category, is_available=True)
    return render(request, 'pets/category_pets.html', {
        'category': category,
        'pets': pets
    })

def pet_detail(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id, is_available=True)
    return render(request, 'pets/pet_detail.html', {'pet': pet})

@login_required(login_url='/accounts/login/')
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    return render(request, 'pets/cart.html', {'cart': cart})

@login_required(login_url='/accounts/login/')
def checkout(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    return render(request, 'pets/checkout.html', {'cart': cart})
