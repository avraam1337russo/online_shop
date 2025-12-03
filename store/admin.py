from django.contrib import admin

# Register your models here.
from .models import Category, Brand, Product, ProductImage

# @admin.register(Category, Brand, ProductImage, Product)
class AdminStore(admin.ModelAdmin):
    list_display = ('name', 'slug', 'price', 'category', 'brand', 'brief_info')
    ordering = ['-created_at', 'name']      # sorting
    search_fields = ['name', 'brand__name', 'category__name'] # admin panel search products
    list_filter = ['name', 'brand__name', 'category__name']  # admin panel right side filter by

    # example for creating the custom field in admin panel
    @admin.display(description="Длина описания", ordering='description')
    def brief_info(self, product: Product):
        return f'Desc length: {len(product.description)} symbols.'



admin.site.register(Product, AdminStore)
admin.site.register(Brand)
admin.site.register(Category)
admin.site.register(ProductImage)
