from django.shortcuts import redirect
from django.contrib import messages
from .models import Subscriber

def subscribe(request):
    if request.method == "POST":
        email = request.POST.get("email")

        if not Subscriber.objects.filter(email=email).exists():
            Subscriber.objects.create(email=email)
            messages.success(request, "Subscribed successfully!")
        else:
            messages.warning(request, "Email already subscribed!")

    return redirect("home")