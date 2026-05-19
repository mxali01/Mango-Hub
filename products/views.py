from django.shortcuts import render
from .models import Order

def home(request):
    return render(request, 'products/home.html')


def menu(request):
    return render(request, 'products/menu.html')


def order(request):

    if request.method == 'POST':

        customer_name = request.POST.get('name')
        phone = request.POST.get('phone')
        order_type = request.POST.get('type')
        address = request.POST.get('address')

        Order.objects.create(
            name=customer_name,
            phone=phone,
            order_type=order_type,
            address=address
        )

        context = {
            'name': customer_name,
            'type': order_type
        }

        return render(request, 'products/success.html', context)

    return render(request, 'products/order.html')