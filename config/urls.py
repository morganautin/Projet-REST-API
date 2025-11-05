"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from core.api import ProductViewSet, CategoryViewSet  # ← import du nouveau ViewSet

# Création du routeur
router = DefaultRouter(trailing_slash=False)

# Enregistrement des routes pour les deux ViewSets
router.register(prefix=r'products', viewset=ProductViewSet, basename='product')
router.register(prefix=r'categories', viewset=CategoryViewSet, basename='category')

# URLs principales
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),
]
