from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from cart.models import Cart

from .models import Order, OrderItem


@login_required
def checkout(request):
    cart = get_object_or_404(Cart, user=request.user)
    items = cart.items.select_related('book')

    if not items:
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart:cart_view')

    order = Order.objects.create(user=request.user)
    total = 0
    for item in items:
        OrderItem.objects.create(order=order, book=item.book, quantity=item.quantity, price=item.book.price)
        total += item.subtotal()
    order.total_price = total
    order.save()
    items.delete()

    messages.success(request, f'Order #{order.id} placed successfully!')
    return redirect('order:order_history')


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).prefetch_related('items')
    return render(request, 'order/order_history.html', {'orders': orders})


@login_required
def admin_order_list(request):
    if not request.user.is_staff:
        return render(request, 'error.html', {'message': 'Access denied'}, status=403)
    orders = Order.objects.all().prefetch_related('items')
    return render(request, 'order/admin_order_list.html', {'orders': orders})