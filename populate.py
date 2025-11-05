import os
import django

# Configura o ambiente Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')  # ajuste para o nome do seu projeto
django.setup()

from products.models import Supplier, Brand, Category, Product

# Fornecedores
fornecedor1 = Supplier.objects.create(name="Fornecedor A", email="a@exemplo.com", is_active=True)
fornecedor2 = Supplier.objects.create(name="Fornecedor B", email="b@exemplo.com", is_active=True)

# Marcas
marca1 = Brand.objects.create(name="Marca Alpha")
marca2 = Brand.objects.create(name="Marca Beta")

# Categorias
cat1 = Category.objects.create(name="Eletrônicos")
cat2 = Category.objects.create(name="Vestuário")

# Produtos
produtos = [
    {"title": "Fone Bluetooth", "supplier": fornecedor1, "brand": marca1, "category": cat1, "price": 199.90, "stock": 8, "min_stock": 5},
    {"title": "Camisa Polo", "supplier": fornecedor2, "brand": marca2, "category": cat2, "price": 89.90, "stock": 3, "min_stock": 5},
    {"title": "Smartwatch", "supplier": fornecedor1, "brand": marca1, "category": cat1, "price": 349.90, "stock": 10, "min_stock": 4},
]

for p in produtos:
    Product.objects.create(**p)

print("✅ Dados inseridos com sucesso!")