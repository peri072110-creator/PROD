from django.urls import reverse_lazy

from .models import Category, Product
from django.views.generic import (ListView, CreateView,
                                  DetailView, UpdateView, DeleteView )

from  .forms import ProductForm

class CategoryListView(ListView):
    queryset = Category.objects.all()
    context_object_name = 'categories'
    template_name = 'lalafo_app/category_list.html'

class ProductListView(ListView):
    queryset = Product.objects.all()
    model = Product
    template_name = "lalafo_app/products.html"
    context_object_name = "products"



class ProductCreateView(CreateView):
    model = Product
    form_class=  ProductForm
    template_name = 'lalafo_app/product_create.html'
    success_url = reverse_lazy('product_list')

class ProductDetailView(DetailView):
    queryset = Product.objects.all()
    template_name = 'lalafo_app/product_detail.html'
    context_object_name = 'product'

class ProductUpdateView(UpdateView):
    queryset = Product.objects.all()
    model = Product
    form_class= ProductForm
    template_name = 'lalafo_app/product_update.html'
    success_url = reverse_lazy('product_list')

class ProductDeleteView(DeleteView):
    queryset = Product.objects.all()
    model = Product
    template_name = 'lalafo_app/product_delete.html'
    success_url = reverse_lazy('product_list')




from django.shortcuts import render
from .models import Product

def product_list(request):
    products = Product.objects.all()
    return render(request, 'lalafo_app/products.html', {'products': products})


from django.shortcuts import render

def category_list(request):
    return render(request, 'lalafo_app/category_list.html')
