from django.shortcuts import render, redirect
from cart.cart import Cart
from .forms import OrderCreateForm
from .models import OrderItem


def order_create(request):
    """Checkout: save the order and its items, empty the cart."""
    cart = Cart(request)
    if len(cart) == 0:                       
        return redirect('cart:cart_detail')

    form = OrderCreateForm(request.POST or None)
    if form.is_valid():
        order = form.save()                  
        for item in cart:                   
            product = item['product']
            OrderItem.objects.create(
                order=order,
                product=product,
                price=product.price,
                quantity=item['quantity'],
            )
            product.stock -= item['quantity'] 
            product.save()
        cart.clear()                         
        return render(request, 'orders/order_created.html', {'order': order})

    return render(request, 'orders/order_create.html', {'form': form, 'cart': cart})