from django import forms
from .models import Cart


class CartUpdateForm(forms.ModelForm):
    class Meta:
        model = Cart
        fields = ["quantity"]
        widgets = {
            "quantity": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 1,
                }
            )
        }

    def clean_quantity(self):
        quantity = self.cleaned_data.get("quantity")

        if quantity is None or quantity < 1:
            raise forms.ValidationError("Quantity must be at least 1.")

        return quantity