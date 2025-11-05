from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('fornecedores/', views.fornecedores, name='fornecedores'),
    path('produtos/', views.produtos, name='produtos'),
]