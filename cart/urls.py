from django.urls import path
from . import views

urlpatterns = [
    path("", views.view_cart, name="view_cart"),
    path("add/<int:book_id>/", views.add_to_cart, name="add_to_cart"),
    path("update/<int:cart_id>/", views.update_quantity, name="update_quantity"),
    path("remove/<int:cart_id>/", views.remove_item, name="remove_item"),
    path("empty/", views.empty_cart, name="empty_cart"),
    path("checkout/", views.checkout, name="checkout"),
]