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

        self.cart[pid] = self.cart.get(pid, 0) - qty
        if not self.cart[pid]:
            return False
        else: 
            self.cart.remove()
        
        

    def clear(self):
        pass

    def save(self):
        self.session.modified = True

    def get_total(self):
        pass