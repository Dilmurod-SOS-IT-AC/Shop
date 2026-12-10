from django.shortcuts import render, get_object_or_404
from .models import Category, Product

def products_list(request, category_id=None):
    categories = Category.objects.all()
    products = Product.objects.filter(is_available=True)
    category = None

    if category_id:
        category = get_object_or_404(Category, id=category_id)
        products = products.filter(category=category)

    query = request.GET.get('q')
    if query:
        products = products.filter(name__icontains=query)

    return render(request, "products/product_list.html", {
        'categories': categories,
        'category': category,
        'products': products,
        'query': query
    })

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk, is_available=True)
    return render(request, "products/product_detail.html", {"product": product})