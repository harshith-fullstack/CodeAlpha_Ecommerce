from decimal import Decimal
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import CheckoutForm, SignUpForm
from .models import Product, Order, OrderItem

def _cart_data(request):
    cart = request.session.get("cart", {})
    items, total, count = [], Decimal("0.00"), 0
    for product_id, quantity in cart.items():
        try:
            product = Product.objects.get(pk=int(product_id))
            quantity = max(1, int(quantity))
            line_total = product.price * quantity
            items.append({"product": product, "quantity": quantity, "line_total": line_total})
            total += line_total
            count += quantity
        except (Product.DoesNotExist, ValueError, TypeError):
            continue
    return items, total, count

def home(request):
    products = Product.objects.all()
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "")
    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query))
    if category:
        products = products.filter(category=category)
    featured = Product.objects.filter(featured=True)[:3]
    _, _, cart_count = _cart_data(request)
    return render(request, "store/home.html", {
        "products": products, "featured": featured, "query": query,
        "selected_category": category, "cart_count": cart_count,
    })

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    related = Product.objects.filter(category=product.category).exclude(pk=product.pk)[:3]
    return render(request, "store/product_detail.html", {"product": product, "related": related})

def add_to_cart(request, product_id):
    if request.method != "POST":
        return redirect("home")
    product = get_object_or_404(Product, pk=product_id)
    cart = request.session.get("cart", {})
    key = str(product.pk)
    current = int(cart.get(key, 0))
    if product.stock <= 0:
        messages.error(request, "This product is currently out of stock.")
    elif current >= product.stock:
        messages.warning(request, "You have reached the available stock limit.")
    else:
        cart[key] = current + 1
        request.session["cart"] = cart
        messages.success(request, f"{product.name} added to your cart.")
    return redirect(request.POST.get("next") or "cart")

def cart(request):
    items, total, count = _cart_data(request)
    return render(request, "store/cart.html", {"items": items, "total": total, "cart_count": count})

def update_cart(request, product_id):
    if request.method == "POST":
        product = get_object_or_404(Product, pk=product_id)
        try:
            quantity = int(request.POST.get("quantity", 1))
        except ValueError:
            quantity = 1
        cart_data = request.session.get("cart", {})
        if quantity <= 0:
            cart_data.pop(str(product_id), None)
        elif quantity <= product.stock:
            cart_data[str(product_id)] = quantity
        else:
            messages.error(request, f"Only {product.stock} units are available.")
        request.session["cart"] = cart_data
    return redirect("cart")

def remove_from_cart(request, product_id):
    if request.method == "POST":
        cart_data = request.session.get("cart", {})
        cart_data.pop(str(product_id), None)
        request.session["cart"] = cart_data
        messages.info(request, "Item removed from your cart.")
    return redirect("cart")

@login_required
def checkout(request):
    items, total, count = _cart_data(request)
    if not items:
        messages.info(request, "Your cart is empty.")
        return redirect("home")
    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                # Recheck stock immediately before creating the order.
                for item in items:
                    product = Product.objects.select_for_update().get(pk=item["product"].pk)
                    if product.stock < item["quantity"]:
                        messages.error(request, f"Not enough stock for {product.name}. Please update your cart.")
                        return redirect("cart")
                data = form.cleaned_data
                order = Order.objects.create(user=request.user, total=total, **data)
                for item in items:
                    product = Product.objects.select_for_update().get(pk=item["product"].pk)
                    OrderItem.objects.create(
                        order=order, product=product, product_name=product.name,
                        quantity=item["quantity"], price=product.price
                    )
                    product.stock -= item["quantity"]
                    product.save(update_fields=["stock"])
            request.session["cart"] = {}
            messages.success(request, f"Order NC-{order.pk:05d} placed successfully!")
            return redirect("orders")
    else:
        form = CheckoutForm(initial={
            "full_name": request.user.get_full_name() or request.user.username,
            "email": request.user.email,
        })
    return render(request, "store/checkout.html", {"form": form, "items": items, "total": total})

@login_required
def orders(request):
    user_orders = Order.objects.filter(user=request.user).prefetch_related("items")
    return render(request, "store/orders.html", {"orders": user_orders})

def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Welcome to NOVA CART. Your account is ready.")
            return redirect("home")
    else:
        form = SignUpForm()
    return render(request, "registration/signup.html", {"form": form})
