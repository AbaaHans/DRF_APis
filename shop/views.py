from rest_framework.viewsets import ReadOnlyModelViewSet, ModelViewSet
from rest_framework.response import Response
from rest_framework.decorators import action
from shop.permissions import IsAdminUser, IsStaffMember, IsAdminOrStaff
from shop.models import Category, Product, Article
from shop.serializers import CategoryDetailSerializer,CategoryListSerializer,ProductDetailSerializer, ProductListSerializer ,ArticleListSerializer, ArticleDetailSerializer



class MultipleSerializerMixin:
    detail_serializer_class = None

    def get_serializer_class(self):
        if self.action == 'retrieve' and self.detail_serializer_class:
            return self.detail_serializer_class
        return super().get_serializer_class()


class AdminCategoryViewSet(MultipleSerializerMixin, ModelViewSet):
    serializer_class = CategoryListSerializer
    detail_serializer_class = CategoryDetailSerializer
    permission_classes = [IsAdminUser, IsStaffMember, IsAdminOrStaff]

    def get_queryset(self):
        return Category.objects.all()

    @action(detail=True, methods=['post'])
    def disable(self, request, pk):
        category = self.get_object()
        category.disable()
        return Response({'message': 'Catégorie désactivée avec succès.'}, status=200)


class CategoryViewSet(MultipleSerializerMixin,ReadOnlyModelViewSet):

    serializer_class = CategoryListSerializer
    detail_serializer_class = CategoryDetailSerializer

    def get_queryset(self):
        return Category.objects.filter(active=True)

    @action(detail=True, methods=['post'])
    def disable(self, request, pk):
        category = self.get_object()
        category.disable()
        return Response({'message': 'Catégorie désactivée avec succès.'}, status=200)
    

class AdminProductViewSet(MultipleSerializerMixin, ModelViewSet):
    
    serializer_class = ProductListSerializer
    detail_serializer_class = ProductDetailSerializer

    def get_queryset(self):
        return Product.objects.all()

    @action(detail=True, methods=['post'])
    def disable(self, request, pk):
        product = self.get_object()
        product.disable()
        return Response({'message': 'Produit désactivé avec succès.'}, status=200)
    
class ProductViewSet(MultipleSerializerMixin, ReadOnlyModelViewSet):
    
    serializer_class = ProductListSerializer
    detail_serializer_class = ProductDetailSerializer
        
    def get_queryset(self):
        queryset = Product.objects.filter(active=True)
        category_id = self.request.GET.get('category_id')
        if category_id is not None:
            queryset = queryset.filter(category_id=category_id)
        return queryset
    
    @action(detail=True, methods=['post'])
    def disable(self, request, pk):
        product = self.get_object()
        product.disable()
        return Response({'message': 'Produit désactivé avec succès.'}, status=200)



class AdminArticleViewSet(MultipleSerializerMixin, ModelViewSet):
    
    serializer_class = ArticleListSerializer

    def get_queryset(self):
         return Article.objects.all()

    @action(detail=True, methods=['post'])
    def disable(self, request, pk):
        article = self.get_object()
        article.disable()
        return Response({'message': 'Article désactivé avec succès.'}, status=200)

class ArticleViewSet(MultipleSerializerMixin, ReadOnlyModelViewSet):

    serializer_class = ArticleListSerializer 
    get_serializer_class = ArticleDetailSerializer

    def get_queryset(self):
        queryset = Article.objects.filter(active=True)
        product_id = self.request.GET.get('product_id')
        if product_id is not None:
            queryset = queryset.filter(product_id=product_id)
        return queryset
    
    @action(detail=True, methods=['post'])
    def disable(self, request, pk):
        article = self.get_object()
        article.disable()
        return Response({'message': 'Article désactivé avec succès.'}, status=200)
    