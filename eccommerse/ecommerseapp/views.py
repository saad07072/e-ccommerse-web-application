from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Product, CartItem, Order
from .forms import SignupForm

# ----------------------------
# Page Views
# ----------------------------

def home(request):
    product_range = range(1, 9)  # for demo images
    return render(request, 'home.html', {'product_range': product_range})

def about(request):
    return render(request, 'about.html')

def blog(request):
    return render(request, 'blog.html')

def contact(request):
    return render(request, 'contact.html')

def wishlist(request):
    return render(request, 'wishlist.html')

def orders(request):
    return render(request, 'orders.html')

def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})


# ----------------------------
# Authentication Views
# ----------------------------

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            return redirect('home')
    else:
        form = SignupForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')


# ----------------------------
# Profile & Cart Views
# ----------------------------

@login_required(login_url='login')
def myprofile(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'authcart/myprofile.html', {'orders': orders})

@login_required(login_url='login')
def cart_view(request):
    return render(request, 'cart.html')


# ----------------------------
# Checkout View for localStorage cart
# ----------------------------

@login_required(login_url='login')
def checkout(request):
    if request.method == 'POST':
        items_json = request.POST.get('itemsJson')
        name = request.POST.get('name')
        email = request.POST.get('email')
        address1 = request.POST.get('address1')
        address2 = request.POST.get('address2')
        city = request.POST.get('city')
        state = request.POST.get('state')
        zip_code = request.POST.get('zip_code')
        phone = request.POST.get('phone')
        amount = request.POST.get('amt')

        full_address = f"{address1}, {address2}, {city}, {state}, {zip_code}"

        order = Order(
            user=request.user,
            items_json=items_json,
            name=name,
            email=email,
            address=full_address,
            phone=phone,
            amount=amount
        )
        order.save()
        return render(request, 'checkout.html', {'thank': True, 'id': order.id})
    return render(request, 'checkout.html')
