from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'category', 'is_published']
    
    # Валидация: цена не может быть отрицательной
    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is None:
            raise forms.ValidationError("Цена обязательна")
        if price < 0:
            raise forms.ValidationError("Цена не может быть отрицательной")
        return price

    # Валидация: название не должно быть пустым
    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not name or not name.strip():
            raise forms.ValidationError("Название не должно быть пустым")
        return name