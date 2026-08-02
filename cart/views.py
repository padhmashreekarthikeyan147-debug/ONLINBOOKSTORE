from django.shortcuts import render


def cart_list(request):
    return render(request, 'cart/cart.html')


def add_to_cart(request):
    return render(request, 'cart/add_to_cart.html')


def remove_from_cart(request, item_id):
    return render(request, 'cart/cart.html')


def update_cart(request, item_id):
    return render(request, 'cart/update_cart.html')