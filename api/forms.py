from django import forms

from .models import Order, Product


class LoginForm(forms.Form):
    """Форма входа"""
    username = forms.CharField(label='Логин')
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)


class ProductForm(forms.ModelForm):
    """Форма для товара"""

    class Meta:
        model = Product
        fields = '__all__'
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }


class OrderForm(forms.ModelForm):
    """Форма для заказа"""

    class Meta:
        model = Order
        fields = '__all__'
