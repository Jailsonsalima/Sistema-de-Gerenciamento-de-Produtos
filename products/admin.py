from django.contrib import admin

# Register your models here.
from .models import Brand, Category, Product, Supplier

# Passo 1: Classe base com configurações comuns
class BaseAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active', 'description', 'created_at', 'updated_at')
    search_fields = ('name',)
    list_filter = ('is_active',)

# Passo 2: Herança para Brand e Category
@admin.register(Brand)
class BrandAdmin(BaseAdmin):
    pass

@admin.register(Category)
class CategoryAdmin(BaseAdmin):
    pass

# Passo 3: Admin personalizado para Product
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'brand', 'category', 'price', 'is_active', 'created_at', 'updated_at')
    search_fields = ('title', 'brand__name', 'category__name')
    list_filter = ('is_active', 'brand', 'category')

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active')
    search_fields = ('name',)
    list_filter = ('is_active',)