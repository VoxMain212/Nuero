from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from .views import (
    BuildViewSet, MotherboardViewSet, CPUViewSet, GPUViewSet,
    RAMViewSet, PSUViewSet, CaseViewSet
)

router = DefaultRouter()
router.register(r'builds', BuildViewSet, basename='builds')
router.register(r'motherboards', MotherboardViewSet, basename='motherboards')
router.register(r'cpus', CPUViewSet, basename='cpus')
router.register(r'gpus', GPUViewSet, basename='gpus')
router.register(r'rams', RAMViewSet, basename='rams')
router.register(r'psus', PSUViewSet, basename='psus')
router.register(r'cases', CaseViewSet, basename='cases')

pr_router = DefaultRouter()
pr_router.register(r'', views.ProductViewSet, basename='product')
faqs_router = DefaultRouter()
faqs_router.register(r'', views.FAQSViewSet, basename='faqs')

urlpatterns = [
    path('profile/', views.user_profile, name='profile'),
    path('components/', include(router.urls)),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('contact/', views.get_contact, name='contact'),
    path('product/', include(pr_router.urls)),
    path('faqs/', include(faqs_router.urls))
]
