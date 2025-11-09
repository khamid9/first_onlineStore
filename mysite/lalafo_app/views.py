from django.urls import reverse_lazy
from .models import Category, Product
from django.views.generic import (ListView, CreateView, DetailView,UpdateView,DeleteView)
from .forms import ProductFrom

class CategoryListView(ListView):
    queryset = Category.objects.all()
    context_object_name = 'categories'
    template_name = 'category_list.html'

class ProductListView(ListView):
    model = Product
    context_object_name = 'products'
    template_name = 'products_list.html'

    def get_queryset(self):
        category_id = self.kwargs.get('pk')
        if category_id:
            return Product.objects.filter(category_id=category_id)
        return Product.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        category_id = self.kwargs.get('pk')
        if category_id:
            context['current_category'] = Category.objects.get(pk=category_id)
        return context

class ProductCreateView(CreateView):
    form_class = ProductFrom
    template_name = 'product_create.html'
    success_url = reverse_lazy('products')

class ProductDetailView(DetailView):
    queryset = Product.objects.all()
    context_object_name = 'product'
    template_name = 'product_detail.html'


class ProductUpdateView(UpdateView):
    queryset = Product.objects.all()
    form_class = ProductFrom
    template_name = 'product_update.html'
    success_url = reverse_lazy('products')


class ProductDeleteView(DeleteView):
    queryset = Product.objects.all()
    template_name = 'Product_delete.html'
    success_url = reverse_lazy('products')