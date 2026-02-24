from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Order, PickupPoint, Product, User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'role', 'is_staff']
    list_filter = ['role', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительно', {'fields': ('role',)}),
    )


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['sku', 'name', 'price', 'category', 'discount', 'quantity']
    list_filter = ['category', 'manufacturer', 'supplier']
    search_fields = ['name', 'sku']


@admin.register(PickupPoint)
class PickupPointAdmin(admin.ModelAdmin):
    list_display = ['city', 'street', 'house', 'postal_code']
    list_filter = ['city']
    search_fields = ['street', 'postal_code']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'product', 'client', 'status', 'order_date']
    list_filter = ['status', 'order_date']
    search_fields = ['order_number', 'pickup_code']
