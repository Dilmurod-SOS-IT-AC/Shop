from decimal import Decimal
from products.models import Product

class Cart:
    def __init__(self, request):
        self.session = request.session
        self.cart = self.session.setdefault('cart', {})

    def add(self, product, qty = 1):
        pid = str(product.id)

        self.cart[pid] = self.cart.get(pid, 0) + qty
        self.save()

    def remove(self, product):
        pid = str(product.id)

        if pid in self.cart:
            del self.cart[pid]
            self.save()

    def clear(self):
        self.session['cart'] = {}
        self.cart = self.session('cart')
        self.save()

    def save(self):
        self.session.modified = True

    def get_total(self):
        return sum((item['total'] for item in self), Decimal('0'))

    def __iter__(self):
        products = Product.objects.filter(id__in=self.cart.keys())
        for product in products:
            qty = self.cart[str(product.id)]
            yield {
                'product': product,
                'quantity': qty,
                'total': product.price * qty,
            }
    def __str__(self):
        return sum(self.cart.values())