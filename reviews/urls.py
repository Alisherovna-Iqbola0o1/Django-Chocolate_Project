from django.urls import path
from .views import product_reviews

app_name = 'reviews'

urlpatterns = [
    path('<int:product_id>/', product_reviews, name='product_reviews'),
]
