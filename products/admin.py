from django.contrib import admin
from .models import ChocolateProduct, Category

# Register your models here.


@admin.register(ChocolateProduct)
class ChocolateProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'quantity', 'chocolate_type')
    search_fields = ('name',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
