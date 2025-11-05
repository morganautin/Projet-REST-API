import logging
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import Product, Category
from .serializers import ProductSerializer, CategorySerializer

# Configuration du niveau de log
logging.basicConfig(level=logging.INFO)

# Création d’un logger pour ce fichier
logger = logging.getLogger(__name__)


# --- PRODUITS ---
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.order_by("-id")
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]

    # Méthode exécutée automatiquement quand un produit est ajouté via POST
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product = serializer.save()

        logger.info("A product is added: id=%s name=%s", product.id, product.name)

        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)


# --- CATEGORIES ---
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.order_by("-id")
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]

    # Méthode exécutée automatiquement quand une catégorie est ajoutée via POST
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        category = serializer.save()

        logger.info("A category is added: id=%s name=%s", category.id, category.name)

        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
