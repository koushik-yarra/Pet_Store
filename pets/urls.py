from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'categories', views.PetCategoryViewSet)
router.register(r'pets', views.PetViewSet)
router.register(r'cart', views.CartViewSet, basename='cart')
router.register(r'orders', views.OrderViewSet, basename='order')

urlpatterns = [
    # Test endpoints
    path('test/', views.test_view, name='test'),
    path('simple/', views.simple_home, name='simple_home'),
    
    # API endpoints
    path('api/', include(router.urls)),
    path('api/auth/', views.AuthView.as_view(), name='auth'),
    
    # Page views
    path('', views.HomeView.as_view(), name='home'),
    path('explore/', views.explore_pets, name='explore_pets'),
    path('category/<str:category_name>/', views.category_pets, name='category_pets'),
    path('pet/<int:pet_id>/', views.pet_detail, name='pet_detail'),
    path('cart/', views.cart_view, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
]
