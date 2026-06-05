from django.contrib import admin
from django.utils.html import format_html
from .models import Product, Category, CarouselImage, Avis, BestSellerCarousel, ProductColor, ProductImage

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

class ProductColorInline(admin.TabularInline):
    model = ProductColor
    extra = 1
    fields = ['color_name', 'color_code', 'stock_quantity', 'additional_price', 'is_active']
    show_change_link = True

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 3
    fields = ['image', 'order', 'image_preview']
    readonly_fields = ['image_preview']

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:60px; height:60px; object-fit:cover; border-radius:8px;"/>',
                obj.image.url
            )
        return "—"
    image_preview.short_description = 'Preview'

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        'image_preview',
        'name',
        'category',
        'price',
        'is_sold_out',
        'is_active',
        'has_colors',
        'created_at'
    ]
    list_editable = ['is_sold_out', 'is_active', 'price']
    list_filter = ['is_sold_out', 'is_active', 'category']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['image_preview_large', 'created_at', 'updated_at']
    inlines = [ProductColorInline, ProductImageInline]

    def has_colors(self, obj):
        return obj.colors.filter(is_active=True).exists()
    has_colors.boolean = True
    has_colors.short_description = 'Has Colors'

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:50px; height:50px; object-fit:cover; border-radius:8px;"/>',
                obj.image.url
            )
        return "No Image"
    image_preview.short_description = 'Photo'

    def image_preview_large(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width:200px; height:200px; object-fit:cover; border-radius:12px;"/>',
                obj.image.url
            )
        return "No Image"
    image_preview_large.short_description = 'Preview'

@admin.register(CarouselImage)
class CarouselImageAdmin(admin.ModelAdmin):
    list_display = ['id', 'order', 'caption', 'is_active']
    list_display_links = ['id']
    list_editable = ['order', 'is_active', 'caption']

@admin.register(Avis)
class AvisAdmin(admin.ModelAdmin):
    list_display = ['name', 'stars', 'comment', 'is_active', 'created_at']
    list_editable = ['is_active']

@admin.register(BestSellerCarousel)
class BestSellerCarouselAdmin(admin.ModelAdmin):
    list_display = ['product', 'order', 'is_active', 'caption']
    list_editable = ['order', 'is_active']
    list_display_links = ['product']
    search_fields = ['product__name']