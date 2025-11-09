from .views import (CategoryListView, ProductListView, ProductCreateView,
                    ProductDetailView,ProductUpdateView,ProductDeleteView)
from django.urls import path

urlpatterns = [
    path('categories/', CategoryListView.as_view(), name='categories'),
    path('products/', ProductListView.as_view(), name='products'),
    path('category/<int:pk>/', ProductListView.as_view(), name='category_products'),
    path('create/', ProductCreateView.as_view(), name='product_create'),
    path('<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
    path('<int:pk>/update/',ProductUpdateView.as_view(), name='product_update'),
    path('<int:pk>/delete/', ProductDeleteView.as_view(), name='product_delete'),

]
