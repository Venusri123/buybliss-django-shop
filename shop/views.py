from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from .forms import CheckoutForm
from decimal import Decimal
from django.contrib import messages
def _get_cart(request):
    return request.session.setdefault('cart', {})
def product_list(request):
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'shop/product_list.html', {'products': products})
def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'shop/product_detail.html', {'product': product})
def add_to_cart(request, product_id):
    cart = _get_cart(request)
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session.modified = True
    messages.success(request, 'Added to cart.')
    return redirect('cart_detail')
def remove_from_cart(request, product_id):
    cart = _get_cart(request)
    cart.pop(str(product_id), None)
    request.session.modified = True
    return redirect('cart_detail')
def cart_detail(request):
    cart = _get_cart(request)
    product_ids = list(map(int, cart.keys()))
    products = Product.objects.filter(id__in=product_ids)
    cart_items = []
    total = Decimal('0.00')
    for p in products:
        qty = cart.get(str(p.id), 0)
        item_total = p.price * qty
        total += item_total
        cart_items.append({'product': p, 'quantity': qty, 'item_total': item_total})
    return render(request, 'shop/cart.html', {'cart_items': cart_items, 'total': total})
def checkout(request):
    cart = _get_cart(request)
    if not cart:
        messages.info(request, 'Your cart is empty.')
        return redirect('product_list')
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # simulate checkout: clear cart and show success
            request.session['cart'] = {}
            messages.success(request, 'Order placed (simulation).')
            return redirect('product_list')
    else:
        form = CheckoutForm()
    return render(request, 'shop/checkout.html', {'form': form})
