from django.core.management.base import BaseCommand
from ecommerseapp.models import Product
import random

class Command(BaseCommand):
    help = 'Create 10 demo products'

    def handle(self, *args, **kwargs):
        Product.objects.all().delete()  # Clear old demo data (optional)
        for i in range(1, 11):
            Product.objects.create(
                name=f'Demo Product {i}',
                description='This is a sample product for testing.',
                price=random.randint(100, 1000),
                image=f'blog/blog-{i}.jpg'  # 👈 just folder + filename
            )
        self.stdout.write(self.style.SUCCESS('✅ Successfully created 10 demo products.'))
