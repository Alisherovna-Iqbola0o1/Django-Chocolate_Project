from django.db import models
from django.conf import settings
from products.models import ChocolateProduct
# Create your models here.

User = settings.AUTH_USER_MODEL

class ProductReview(models.Model):
    class Rating(models.IntegerChoices):
        ONE = 1, '1'
        TWO = 2, '2'
        THREE = 3, '3'
        FOUR = 4, '4'
        FIVE = 5, '5'

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(ChocolateProduct, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(choices=Rating.choices)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product')

    def __str__(self):
        return f"{self.product.name} - {self.rating}"
