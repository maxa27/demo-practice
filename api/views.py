from django.contrib.auth import authenticate, login, logout
from django.shortcuts import get_object_or_404, redirect, render

from .forms import OrderForm, ProductForm
from .models import Order, Product


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('product_list')
        else:
            return render(request, 'login.html', {'error': 'Неверный логин или пароль'})

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


def guest_products(request):
    products = Product.objects.all()
    return render(request, 'guest_products.html', {'products': products})



def product_list(request):
    products = Product.objects.all()
    user = request.user

    if not user.is_authenticated:
        return redirect('guest_products')

    if user.role == 'client':
        return render(request, 'products.html', {
            'products': products,
            'show_filters': False
        })

    search = request.GET.get('search', '')
    category = request.GET.get('category', '')
    sort = request.GET.get('sort', '')

    if search:
        products = products.filter(name__icontains=search)

    if category:
        products = products.filter(category=category)

    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')

    categories = Product.objects.values_list('category', flat=True).distinct()

    return render(request, 'products.html', {
        'products': products,
        'categories': categories,
        'search': search,
        'selected_category': category,
        'sort': sort,
        'show_filters': True
    })



def product_create(request):
    if not request.user.is_authenticated or request.user.role != 'admin':
        return redirect('product_list')

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()

    return render(request, 'product_form.html', {
        'form': form,
        'title': 'Добавить товар'
    })


def product_edit(request, pk):
    if not request.user.is_authenticated or request.user.role != 'admin':
        return redirect('product_list')

    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)

    return render(request, 'product_form.html', {
        'form': form,
        'title': 'Редактировать товар'
    })


def product_delete(request, pk):
    if not request.user.is_authenticated or request.user.role != 'admin':
        return redirect('product_list')

    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        product.delete()
        return redirect('product_list')

    return render(request, 'product_confirm_delete.html', {'product': product})



def order_list(request):
    """Список заказов"""
    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.role == 'client':
        orders = Order.objects.filter(client=request.user)
    else:
        orders = Order.objects.all()

    return render(request, 'orders.html', {'orders': orders})


def order_create(request):
    if not request.user.is_authenticated or request.user.role != 'admin':
        return redirect('order_list')

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('order_list')
    else:
        form = OrderForm()

    return render(request, 'order_form.html', {
        'form': form,
        'title': 'Добавить заказ'
    })


def order_edit(request, pk):
    if not request.user.is_authenticated or request.user.role != 'admin':
        return redirect('order_list')

    order = get_object_or_404(Order, pk=pk)

    if request.method == 'POST':
        form = OrderForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            return redirect('order_list')
    else:
        form = OrderForm(instance=order)

    return render(request, 'order_form.html', {
        'form': form,
        'title': 'Редактировать заказ'
    })


def order_delete(request, pk):
    if not request.user.is_authenticated or request.user.role != 'admin':
        return redirect('order_list')

    order = get_object_or_404(Order, pk=pk)

    if request.method == 'POST':
        order.delete()
        return redirect('order_list')

    return render(request, 'order_confirm_delete.html', {'order': order})
