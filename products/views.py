from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Product, Category, CarouselImage, Avis, BestSellerCarousel, ProductColor
from cart.cartt import Cart

def home(request):
    categories = Category.objects.all()
    selected_category = request.GET.get('category')
    search_query = request.GET.get('search', '')
    
    products = Product.objects.filter(is_active=True)
    
    if selected_category:
        products = products.filter(category__slug=selected_category)
    
    if search_query:
        products = products.filter(name__icontains=search_query)

    carousel_images = CarouselImage.objects.filter(is_active=True)
    best_seller_slides = BestSellerCarousel.objects.filter(is_active=True).select_related('product')
    avis = Avis.objects.filter(is_active=True)
    cart = Cart(request)

    context = {
        'products': products,
        'categories': categories,
        'selected_category': selected_category,
        'search_query': search_query,
        'carousel_images': carousel_images,
        'best_seller_slides': best_seller_slides,
        'avis': avis,
        'cart_count': cart.get_count(),
    }
    return render(request, 'products/home.html', context)

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    colors = product.colors.filter(is_active=True, stock_quantity__gt=0) if not product.is_sold_out else []
    categories = Category.objects.all()
    cart = Cart(request)
    
    # Check if product has any available colors
    has_available_colors = colors.exists()
    
    return render(request, 'products/detail.html', {
        'product': product,
        'colors': colors,
        'has_available_colors': has_available_colors,
        'categories': categories,
        'cart_count': cart.get_count(),
    })