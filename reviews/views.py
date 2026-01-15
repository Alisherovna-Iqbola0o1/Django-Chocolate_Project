from django.shortcuts import render, get_object_or_404
from products.models import ChocolateProduct

# Create your views here.

def product_reviews(request, product_id):
    product = get_object_or_404(ChocolateProduct, id=product_id)
    reviews = product.reviews.all()
    return render(request, 'reviews/list.html', {'product': product, 'reviews': reviews})
