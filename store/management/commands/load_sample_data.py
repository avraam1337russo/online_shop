from django.core.management.base import BaseCommand
from store.models import Category, Brand, Product


class Command(BaseCommand):
    help = 'Load sample data'

    def handle(self, *args, **kwargs):
        # Создание категорий
        women = Category.objects.create(name='Женщинам', slug='women')
        men = Category.objects.create(name='Мужчинам', slug='men')
        accessories = Category.objects.create(name='Аксессуары', slug='accessories')

        # Создание брендов
        gucci = Brand.objects.create(name='Gucci', slug='gucci')
        prada = Brand.objects.create(name='Prada', slug='prada')

        # Создание товаров
        Product.objects.create(
            name='Элегантное платье с принтом',
            slug='elegant-dress',
            description='Роскошное платье от Gucci',
            price=45000,
            old_price=65000,
            category=women,
            brand=gucci,
            is_featured=True,
            color='Черный',
            available_sizes=['S', 'M', 'L']
        )

        self.stdout.write(self.style.SUCCESS('Sample data loaded'))