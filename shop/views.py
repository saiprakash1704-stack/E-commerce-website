from django. shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from .forms import SignUpForm
from .models import *
from django.shortcuts import render, get_object_or_404



def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)

            full_name = form.cleaned_data["full_name"]
            parts = full_name.split(" ", 1)
            user.first_name = parts[0]
            if len(parts) > 1:
                user.last_name = parts[1]
            user.email = form.cleaned_data["email"]
            user.save()

            Profile.objects.create(
                user=user,
                mobile=form.cleaned_data["mobile"],
                school_class=form.cleaned_data["school_class"],
                preferred_language=form.cleaned_data["preferred_language"],
            )

            login(request, user)
            messages.success(request, "Account created successfully!")
            return redirect("home")        
        else:
            pass

    else:
        form = SignUpForm()

    return render(request, "shop/signup.html", {"form": form})

    

def home(request):
    return render(request, 'shop/index.html')   


def login_view(request):
    if request.method == "POST":
        email = request.POST.get("username")     
        password = request.POST.get("password")

        
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Logged in successfully")
            return redirect("home")              
        else:
            messages.error(request, "Invalid email or password")

    return render(request, "shop/login.html")

def collections(request):
    category = Category.objects.filter(status=False)
    return render(request, 'shop/collections.html', {'category': category})


def products_by_category(request, cid):
    category = get_object_or_404(Category, id=cid, status=False)
    products = Product.objects.filter(category=category, status=False)
    return render(request, 'shop/products.html', {
        'category': category,
        'products': products
    })


def product_details(request, id):
    product = get_object_or_404(Product, id=id, status=False)
    return render(request, 'shop/product_details.html', {'product': product})