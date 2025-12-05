from django.shortcuts import render
from django.http import JsonResponse
from .models import Product

# Create your views here.
def Home(request):
    products = Product.objects.all()
    context = {
        'products': products
    }
    return render(request, 'blogs/home.html', context)