def cart_item_count(request):
    cart = request.session.get('cart', {})
    total = sum(cart.values())
    return {'cart_item_count': total}
