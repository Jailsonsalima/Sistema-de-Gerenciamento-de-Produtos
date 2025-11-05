from django.shortcuts import render, redirect

# Create your views here.


from .models import Product, Supplier
from .forms import ProductForm, SupplierForm

def home(request):
    products = Product.objects.all()
    return render(request, 'products/home.html', {'products': products})

def fornecedores(request):
    suppliers = Supplier.objects.all()
    form = SupplierForm()
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('fornecedores')
    return render(request, 'products/fornecedores.html', {'form': form, 'suppliers': suppliers})

def produtos(request):
    products = Product.objects.all()
    form = ProductForm()
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('produtos')
    return render(request, 'products/produtos.html', {'form': form, 'products': products})




