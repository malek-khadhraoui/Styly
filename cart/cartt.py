from products.models import Product, ProductColor
from collections import defaultdict


class Cart:
    def __init__(self, request):
        self.session = request.session
        self.cart = self.session.get('cart')
        if not self.cart:
            self.cart = self.session['cart'] = {}

    def add(self, product, quantity=1, color_id=None):
        product_id = str(product.id)
        key = f"{product_id}_{color_id}" if color_id else product_id
        if key not in self.cart:
            self.cart[key] = {
                'product_id': product_id,
                'color_id': color_id,
                'quantity': 0,
                'price': str(product.price),
            }
        self.cart[key]['quantity'] += quantity
        self.save()

    def update(self, key, quantity):
        if key in self.cart:
            if quantity <= 0:
                del self.cart[key]
            else:
                self.cart[key]['quantity'] = quantity
            self.save()

    def remove(self, key):
        if key in self.cart:
            del self.cart[key]
            self.save()

    def get_items(self):
        grouped = defaultdict(lambda: {
            'product': None,
            'variants': [],
        })
        keys_to_remove = []

        for key, value in self.cart.items():
            try:
                product = Product.objects.get(id=value['product_id'])
            except Product.DoesNotExist:
                keys_to_remove.append(key)
                continue

            color = None
            if value.get('color_id'):
                try:
                    color = ProductColor.objects.get(id=value['color_id'])
                except ProductColor.DoesNotExist:
                    color = None

            grouped[product.id]['product'] = product
            grouped[product.id]['variants'].append({
                'key': key,
                'color': color,
                'quantity': value['quantity'],
                'price': float(value['price']),
                'subtotal': float(value['price']) * value['quantity'],
            })

        for key in keys_to_remove:
            del self.cart[key]
        if keys_to_remove:
            self.save()

        return grouped.values()

    def get_total(self):
        total = 0
        for item in self.cart.values():
            total += float(item['price']) * item['quantity']
        return total

    def get_count(self):
        return sum(item['quantity'] for item in self.cart.values())

    def save(self):
        self.session['cart'] = self.cart
        self.session.modified = True