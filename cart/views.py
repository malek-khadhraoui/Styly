from django.shortcuts import redirect, render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from products.models import Product, Category, ProductColor
from .cartt import Cart


@csrf_exempt
def cart_add(request, product_id):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    cart = Cart(request)

    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return JsonResponse({'error': 'Product not found'}, status=404)

    if product.is_sold_out:
        return JsonResponse({'error': 'Product is sold out'}, status=400)

    quantity = int(request.POST.get('quantity', 1))
    color_id = request.POST.get('color_id')

    color = None
    if color_id:
        try:
            color = ProductColor.objects.get(id=color_id, product=product)
        except ProductColor.DoesNotExist:
            return JsonResponse({'error': 'Invalid color'}, status=400)

    cart.add(product, quantity, color_id=color_id)

    return JsonResponse({
        'success': True,
        'cart_count': cart.get_count()
    })


@csrf_exempt
def cart_update(request, key):  
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    cart = Cart(request)
    quantity = int(request.POST.get('quantity', 1))
    cart.update(key, quantity)

    return JsonResponse({
        'success': True,
        'cart_count': cart.get_count(),
        'cart_total': cart.get_total()
    })


def cart_detail(request):
    cart = Cart(request)
    categories = Category.objects.all()

    return render(request, 'cart/cart.html', {
        'cart_items': cart.get_items(),  
        'categories': categories,
        'cart_count': cart.get_count(),
        'cart_total': cart.get_total(),
    })


def cart_remove(request, key):
    cart = Cart(request)
    cart.remove(key)
    return JsonResponse({
        'success': True,
        'cart_count': cart.get_count(),
        'cart_total': cart.get_total(),
    })