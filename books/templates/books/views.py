from django.shortcuts import render


def book_detail(request):
    return render(request, "books/book_detail.html")