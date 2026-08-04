from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from cart.models import Cart


@login_required
def checkout(request):
    cart_items = Cart.objects.filter(user=request.user).select_related("book")

    if not cart_items.exists():
        messages.error(request, "Your cart is empty.")
        return redirect("cart:view_cart")

    total = 0

    for item in cart_items:

        if item.quantity > item.book.stock:
            messages.error(
                request,
                f"Only {item.book.stock} copies of '{item.book.title}' are available."
            )
            return redirect("cart:view_cart")

        total += item.subtotal

    context = {
        "cart_items": cart_items,
        "total": total,
    }

    return render(request, "checkout/checkout.html", context)