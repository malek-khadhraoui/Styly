from django.shortcuts import redirect, render
from .models import Order, OrderItem
from .forms import OrderForm
from cart.cartt import Cart
from products.models import Category


def checkout(request):
    cart = Cart(request)

    if request.method == "POST":
        # ✅ Create order with CORRECT field names
        order = Order.objects.create(
            full_name=request.POST.get("full_name"),
            phone=request.POST.get("phone"),
            wilaya=request.POST.get("wilaya"),
            address=request.POST.get("address"),
            note=request.POST.get("note", ""),
            total_price=cart.get_total(),
        )

        # ✅ LOOP THROUGH GROUPED CART ITEMS
        for item in cart.get_items():
            product = item['product']

            for v in item['variants']:
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    product_name=product.name,
                    product_price=v['price'],
                    quantity=v['quantity'],
                )

        # ✅ Clear cart after successful order
        cart.cart.clear()
        cart.save()

        return redirect("order_success")

    return render(request, "orders/checkout.html", {
        "cart_total": cart.get_total(),
        "cart_count": cart.get_count(),
    })


def order_success(request):
    categories = Category.objects.all()
    return render(request, 'orders/success.html', {
        'categories': categories,
        'cart_count': 0,
    })