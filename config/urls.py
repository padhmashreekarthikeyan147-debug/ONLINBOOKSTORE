from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    # Home page → Book List
    path("", lambda request: redirect("/book/")),

    # Admin
    path("admin/", admin.site.urls),

    # Book App
    path("book/", include("book.urls")),

    # Cart App
    path("cart/", include("cart.urls")),
]