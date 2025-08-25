from rest_framework import routers
from django.contrib import admin
from django.urls import path, include
from shop.views import AdminArticleViewSet, AdminCategoryViewSet, AdminProductViewSet, ArticleViewSet, CategoryViewSet, ProductViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = routers.SimpleRouter()
router.register('category', CategoryViewSet , basename='category')
router.register('product', ProductViewSet, basename='product')
router.register('article', ArticleViewSet, basename='article')

# Admin URL for CategoryViewSet, ProductViewSet, and ArticleViewSet
router.register('admin/product', AdminProductViewSet, basename='admin-product')
router.register('admin/article', AdminArticleViewSet, basename='admin-article')
router.register('admin/category', AdminCategoryViewSet,  basename='admin-category')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/', include(router.urls))
]
