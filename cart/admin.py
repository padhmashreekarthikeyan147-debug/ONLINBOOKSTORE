from django.contrib import admin
from .models import Cart, CartItem


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'created_date',
        'updated_date'
    )

    search_fields = (
        'user__username',
    )

    list_filter = (
        'created_date',
    )


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'cart',
        'book',
        'quantity',
        'total_price'
    )

    search_fields = (
        'book__title',
        'cart__user__username',
    )

    list_filter = (
        'book',
    )