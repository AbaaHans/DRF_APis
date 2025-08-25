from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from shop.models import Category, Product, Article



class ProductDetailSerializer(ModelSerializer):

    articles = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'date_created', 'date_updated', 'name', 'category', 'articles']
    def get_articles(self, instance):
        queryset = instance.articles.filter(active=True)
        serializer = ArticleListSerializer(queryset, many=True)
        return serializer.data


class ProductListSerializer(ModelSerializer):
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'date_created', 'date_updated', 'category', 'articles','ecoscore']

    def validate_name(self, value):
        if Product.objects.filter(name=value).exists():
            raise serializers.ValidationError("Le nom du produit existe déjà.")
        return value
    
    def validate(self, data):
        if data['name'] not in data['category'].name:
            raise serializers.ValidationError("Le nom du produit est requis dans le nom de la catégorie.")
        return data


class CategoryListSerializer(ModelSerializer):
    
    class Meta:
        model = Category
        fields = ['id', 'name','description' ,'date_created', 'date_updated','products']

    def validate_name(self, value):
        if Category.objects.filter(name=value).exists():
            raise serializers.ValidationError("Le nom de la catégorie existe.")
        return value

    def validate(self, data):
        if data['name'] not in data['description']:
            raise serializers.ValidationError("Le nom de la catégorie est requis.")
        return data
    

class CategoryDetailSerializer(ModelSerializer):

    products = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'date_created', 'date_updated', 'products']

    def get_products(self, instance):
        queryset = instance.products.filter(active=True)
        serializer = ProductListSerializer(queryset, many=True)
        return serializer.data


class ArticleDetailSerializer(ModelSerializer):

    product = serializers.SerializerMethodField()

    class Meta:
        model = Article
        fields = ['id', 'date_created', 'date_updated', 'name', 'description', 'active', 'price', 'product']

    def get_product(self, instance):
        queryset = instance.product.filter(active=True)
        serializer = ProductDetailSerializer(queryset, many=True)
        return serializer.data
    

class ArticleListSerializer(ModelSerializer):
    
    class Meta:
        model = Article
        fields = ['id', 'date_created', 'date_updated', 'name', 'price', 'product']

    def validate_price(self, value):
        if value <= 1:
            raise serializers.ValidationError("Le prix doit être supérieur à zéro.")
        return value
    
    def validate_product(self, value):
        if not value.active:
            raise serializers.ValidationError("Le produit doit être actif.")
        return value