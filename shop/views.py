from django.shortcuts import render

# Create your views here.
from .models import Order

def order_list(request):
    orders = Order.objects.all()
    return render(request, "shop/order_list.html", {"orders": orders})
