from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter


pr_router = DefaultRouter()
pr_router.register(r'', views.ProductViewSet, basename='product')
bl_router = DefaultRouter()
bl_router.register(r'', views.BuildViewSet, basename='build')

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('contact/', views.get_contact, name='contact'),
    path('product/', include(pr_router.urls)),
    path('builds/', include(bl_router.urls))
]
