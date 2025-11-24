from django.shortcuts import get_object_or_404, render , redirect
from django.http import HttpResponse , HttpResponseForbidden
from .models import *
from .filters import ProductFilter
from django.contrib.auth.decorators import login_required
from accounts.decorators import role_required

# Create your views here.
def home(request):
    return HttpResponse("Welcome to the Playground!")

def hello(request):
    return render(request, 'hello.html', {'name': 'healthycare Playground'})

def user_products(request):
    products = Product.objects.all()
    context = {'products': products}
    return render(request, 'user_product.html', context)

def customers(request, pk_test):
    # Fetch a specific customer by ID (or show 404 if not found)
    customer_obj = get_object_or_404(Customer, id=pk_test)

    # Get all orders of this specific customer
    orders = customer_obj.order_set.select_related('product').all()

    context = {
        'customer': customer_obj,
        'orders': orders
    }
    return render(request, 'customer.html', context)

# 🟣 DASHBOARD (Protected Page)
@role_required(allowed_roles=['admin'])
def dashboard(request):
    customers = Customer.objects.all()
    products = Product.objects.all()
    orders = Order.objects.select_related('customer', 'product').all()

    orders_count = orders.count()
    ordered_customers = Customer.objects.filter(order__isnull=False).distinct()

   
    products_filter = ProductFilter(request.GET, queryset=products)
    products = products_filter.qs  # filtered result


    context = {
        'customers': customers,
        'products': products,
        'orders': orders,
        'orders_count': orders_count,
        'ordered_customers': ordered_customers,
        'product_filters': products_filter,
    }
    if request.user.role != 'admin':
        return HttpResponseForbidden("You are not allowed to access this page.")
    return render(request, 'dashboard.html', context)

def createProduct(request):
    from .forms import ProductForm

    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProductForm()

    context = {'form': form}
    return render(request, 'order_form.html', context)

def createOrder(request):
    from .forms import OrderForm

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = OrderForm()

    context = {'form': form}
    return render(request, 'order_form.html', context)

def editProduct(request, pk):
    from .forms import ProductForm

    product = Product.objects.get(id=pk)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProductForm(instance=product)

    context = {'form': form}
    return render(request, 'product_form.html', context)

def deleteProduct(request, pk):
    product = Product.objects.get(id=pk)

    if request.method == 'POST':
        product.delete()
        return redirect('dashboard')

    context = {'item': product}
    return render(request, 'delete.html', context)