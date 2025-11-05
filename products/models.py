from django.db import models

# Create your models here.

def get_default_supplier():
    from .models import Supplier
    supplier, created = Supplier.objects.get_or_create(
        name="Fornecedor Padrão",
        defaults={"is_active": True}
    )
    return supplier.id


class BaseModel(models.Model):
    is_active = models.BooleanField(default=True, verbose_name='Ativo')
    description = models.TextField(null=True, blank=True, verbose_name='Descrição')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Criado em')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Atualizado em')

    class Meta:
        abstract = True  # Não cria tabela no banco
    
class Brand(BaseModel):
    name = models.CharField(max_length=100, verbose_name='Nome')
    class Meta:
        ordering = ['name']
        verbose_name = 'Marca'

    def __str__(self):
        return self.name

class Category(BaseModel):
    name = models.CharField(max_length=100, verbose_name='Nome')

    class Meta:
        ordering = ['name']
        verbose_name = 'Categoria'

    def __str__(self):
        return self.name
    
class Supplier(models.Model):
    name = models.CharField(max_length=100, verbose_name='Nome')
    email = models.EmailField(default='padrao@exemplo.com', verbose_name='E-mail')
    is_active = models.BooleanField(default=True, verbose_name='Ativo')

    class Meta:
        ordering = ['name']
        verbose_name = 'Fornecedor'

    def __str__(self):
        return self.name


class Product(BaseModel):
    title = models.CharField(max_length=100, verbose_name='Título')
    supplier = models.ForeignKey(Supplier, on_delete=models.PROTECT, default=get_default_supplier, related_name='products', verbose_name='Fornecedor')
    stock = models.PositiveIntegerField(default=0, verbose_name='Estoque')
    min_stock = models.PositiveIntegerField(default=1 ,verbose_name='Estoque Mínimo')
    
   
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, 
                              related_name='products', verbose_name='Marca')
    category = models.ForeignKey(Category, on_delete=models.PROTECT,
                                 related_name='products', verbose_name='Categoria')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Preço')

    class Meta:
        ordering = ['title'] # Ordena os títulos de A a Z
        verbose_name = 'Produto' # Mostra o nome para Marca ao invés de Brand

    def __str__(self):
        return self.title

