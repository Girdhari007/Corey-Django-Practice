import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'corey_django_practice.settings')
django.setup()

from blogs.models import Product

# Clear existing products
Product.objects.all().delete()

# Add sample products
products_data = [
    {'name': 'Laptop', 'description': 'High-performance laptop for work and gaming', 'price': 999.99, 'quantity': 15},
    {'name': 'Mouse', 'description': 'Wireless ergonomic mouse', 'price': 29.99, 'quantity': 50},
    {'name': 'Keyboard', 'description': 'Mechanical gaming keyboard with RGB', 'price': 129.99, 'quantity': 30},
    {'name': 'Monitor', 'description': '27-inch 4K curved monitor', 'price': 449.99, 'quantity': 20},
    {'name': 'Headphones', 'description': 'Noise-cancelling wireless headphones', 'price': 199.99, 'quantity': 25},
    {'name': 'USB-C Hub', 'description': 'Multi-port USB-C hub for connectivity', 'price': 49.99, 'quantity': 40},
]

for product_data in products_data:
    Product.objects.create(**product_data)

print("Sample products added successfully!")
