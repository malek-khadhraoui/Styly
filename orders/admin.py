from django.contrib import admin
from .models import Order, OrderItem
from django.utils.html import format_html


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    fields = ['product', 'product_name', 'product_price', 'quantity', 'get_total_display']
    readonly_fields = ['get_total_display']
    can_delete = True

    def get_total_display(self, obj):
        if obj.product_price is None or obj.quantity is None:
            return "0 TND"
        return f"{obj.get_total()} TND"
    get_total_display.short_description = 'Total'


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'full_name',
        'phone',
        'wilaya',
        'total_price',
        'status',
        'status_badge',
        'created_at'
    ]
    list_filter = ['status', 'wilaya', 'created_at']
    search_fields = ['full_name', 'phone']
    readonly_fields = [
        'created_at'
    ]
    list_editable = ['status']
    inlines = [OrderItemInline]

    def status_badge(self, obj):
        colors = {
            'pending':   '#f59e0b',
            'confirmed': '#10b981',
            'cancelled': '#ef4444',
        }
        color = colors.get(obj.status, '#888')
        return format_html(
            '<span style="background:{}; color:white; padding:4px 10px; '
            'border-radius:20px; font-size:11px; font-weight:bold;">{}</span>',
            color,
            obj.get_status_display()
        )
    status_badge.short_description = 'Statut'

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related('items')