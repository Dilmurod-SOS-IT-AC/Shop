from django.urls import path 
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.products_list, name='product_list'),
    path('category/<int:category_id>', views.products_list, name='by_category'),
    path('category/<int:pk>', views.product_detail, name='product_details'),
]