from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Cart
from book.models import Book


# ==========================
# View Cart
# ==========================
@login_required
def view_cart(request):
    cart_items = Cart.objects.filter(user=request.user)

    total = sum(item.subtotal for item in cart_items)
    total_items = sum(item.quantity for item in cart_items)

    return render(request, "cart/cart.html", {
        "cart_items": cart_items,
        "total": total,
        "total_items": total_items,
    })


# ==========================
# Add to Cart
# ==========================
@login_required
def add_to_cart(request, book_id):

    book = get_object_or_404(Book, id=book_id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        book=book,
        defaults={"quantity": 1}
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    messages.success(request, "Book added to cart successfully!")

    return redirect("view_cart")


# ==========================
# Update Quantity
# ==========================
@login_required
def update_quantity(request, cart_id):

    cart_item = get_object_or_404(
        Cart,
        id=cart_id,
        user=request.user
    )

    if request.method == "POST":

        quantity = int(request.POST.get("quantity"))

        if quantity > 0:
            cart_item.quantity = quantity
            cart_item.save()
            messages.success(request, "Quantity updated successfully!")

        else:
            messages.error(request, "Quantity must be greater than zero.")

    return redirect("view_cart")


# ==========================
# Remove Item
# ==========================
@login_required
def remove_item(request, cart_id):

    cart_item = get_object_or_404(
        Cart,
        id=cart_id,
        user=request.user
    )

    cart_item.delete()

    messages.success(request, "Item removed from cart.")

    return redirect("view_cart")


# ==========================
# Empty Cart
# ==========================
@login_required
def empty_cart(request):

    Cart.objects.filter(user=request.user).delete()

    messages.success(request, "Cart emptied successfully.")

    return redirect("view_cart")


# ==========================
# Checkout
# ==========================
@login_required
def checkout(request):

    cart_items = Cart.objects.filter(user=request.user)

    if not cart_items.exists():
        messages.error(request, "Your cart is empty.")
        return redirect("view_cart")

    total = sum(item.subtotal for item in cart_items)

    return render(request, "cart/checkout.html", {
        "cart_items": cart_items,
        "total": total,
    })