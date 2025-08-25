from unittest import mock
from django.urls import reverse_lazy
from rest_framework.test import APITestCase
from shop.models import Category, Product
from shop.mocks import mock_open_food_facts_success, ECOSCORE_GRADE

class ShopAPITestCase(APITestCase):


    @classmethod
    def setUpTestData(cls):
        cls.category = Category.objects.create(name='Fruits', active=True)
        cls.product = Product.objects.create(
            name='Kiwi', category=cls.category, active=True
        )
        cls.product_2 = Product.objects.create(
            name='Banana', category=cls.category, active=False
        )
        cls.article = cls.product.articles.create(name='Kiwi Bio', price=1.0, active=True)
        cls.article_2 = cls.product.articles.create(name='Kiwi Non Bio', price=0.8, active=False)
        cls.article_3 = cls.product_2.articles.create(name='Banana Bio', price=1.2, active=True)

    def format_datetime(self, value):
        return value.strftime('%Y-%m-%dT%H:%M:%S.%fZ')

    def get_article_detail_data(self, articles):
        return [
            {
                'id': article.pk,
                'name': article.name,
                'price': str(article.price),
                'date_created': self.format_datetime(article.date_created),
                'date_updated': self.format_datetime(article.date_updated),
            }
            for article in articles
        ]

    def get_product_detail_data(self, product):
    # Modifions les données attendues pour le détail d'un produit en ajoutant l'ecoscore
        return {
            'id': product.pk,
            'name': product.name,
            'date_created': self.format_datetime(product.date_created),
            'date_updated': self.format_datetime(product.date_updated),
            'category': product.category_id,
            'articles': self.get_article_detail_data(product.articles.filter(active=True)),
            'ecoscore': ECOSCORE_GRADE  # la valeur de l'ecoscore provient de notre constante utilisée dans notre mock
        }

    def get_category_detail_data(self, category):
        return {
            'id': category.pk,
            'name': category.name,
            'date_created': self.format_datetime(category.date_created),
            'date_updated': self.format_datetime(category.date_updated),
            'products': self.get_product_list_data(category.products.filter(active=True))
        }   

class TestCategory(ShopAPITestCase):

    url = reverse_lazy('category-list')

    def test_list(self):
        category = Category.objects.create(name='Fruits', active=True)
        Category.objects.create(name='Légumes', active=False)
        
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)

        excepted = [
            {
                'id': category.id,
                'name': category.name,
                'date_created': self.format_datetime(category.date_created),
                'date_updated': self.format_datetime(category.date_updated),
            }
        ]

        self.assertEqual(response.json(), excepted)

    def test_create(self):
        self.assertFalse(Category.objects.exists())
        response = self.client.post(self.url, data={'name': 'Tentative'})
        self.assertEqual(response.status_code, 405)
        self.assertFalse(Category.objects.exists())
    
    def test_detail(self):
        url_detail = reverse('category-detail', kwargs={'pk': self.category.id})
        response = self.client.get(url_detail)  
        self.assertEqual(response.status_code, 200)
        expected = {
            'id': self.category.id,
            'name': self.category.name,
            'date_created': self.format_datetime(self.category.date_created),
            'date_updated': self.format_datetime(self.category.date_updated),
            'products': self.get_product_details(self.category.products.filter(active=True))
        }
        self.assertEqual(response.json(), expected)

        

class TestProduct(ShopAPITestCase):

    list_url = reverse_lazy('product-list')

    

    @mock.patch('shop.models.Product.call_external_api', mock_open_food_facts_success)
    def test_list(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.get_product_detail_data([self.product, self.product_2]) ,response.json()['resultat'])


    def test_detail(self):
        url = reverse_lazy('product-detail', args=[self.product1.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        expected = {
            'id': self.product1.id,
            'name': self.product1.name,
            'category': self.category.id,
            'date_created': self.format_datetime(self.product1.date_created),
            'date_updated': self.format_datetime(self.product1.date_updated),
        }
        self.assertEqual(response.json(), expected)
    
    @mock.patch('shop.models.Product.call_external_api', mock_open_food_facts_success)
    def test_list_filter(self):
        response = self.client.get(self.list_url, {'category': self.category.id})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.get_product_detail_data([self.product1]), response.json()['results'])

    def test_create(self):
        self.assertFalse(Product.objects.exists())
        response = self.client.post(self.list_url, data={
            'name': 'Tentative',
            'category': self.category.id
        })
        self.assertEqual(response.status_code, 405)
        self.assertFalse(Product.objects.exists())
    
    def test_delete(self):
        url = reverse_lazy('product-detail', args=[self.product1.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 405)
        self.assertTrue(Product.objects.filter(id=self.product1.id).exists())