from django.core.management.base import BaseCommand
from products.models import Category, Product
from datetime import date
import random

class Command(BaseCommand):
    help = 'Заполняет базу данных тестовыми товарами'

    def handle(self, *args, **kwargs):
        self.stdout.write('Заполнение базы данных тестовыми товарами...')

        categories_data = [
            {'name': 'Электроника', 'slug': 'electronics'},
            {'name': 'Одежда', 'slug': 'clothing'},
            {'name': 'Книги', 'slug': 'books'},
            {'name': 'Дом и сад', 'slug': 'home-garden'},
            {'name': 'Спорт', 'slug': 'sports'},
            {'name': 'Игрушки', 'slug': 'toys'},
        ]

        categories = []
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults={'name': cat_data['name']}
            )
            categories.append(category)
            self.stdout.write(f'  ✅ Создана категория: {category.name}')

        products_data = [
            {'name': 'Смартфон', 'desc': 'Мощный смартфон', 'price': 50000, 'category': 'electronics'},
            {'name': 'Ноутбук', 'desc': 'Профессиональный ноутбук', 'price': 75000, 'category': 'electronics'},
            {'name': 'Наушники', 'desc': 'Беспроводные наушники', 'price': 15000, 'category': 'electronics'},
            {'name': 'Куртка', 'desc': 'Тёплая зимняя куртка', 'price': 12000, 'category': 'clothing'},
            {'name': 'Джинсы', 'desc': 'Классические джинсы', 'price': 5000, 'category': 'clothing'},
            {'name': 'Кроссовки', 'desc': 'Спортивные кроссовки', 'price': 8000, 'category': 'clothing'},
            {'name': 'Война и мир', 'desc': 'Классический роман', 'price': 1200, 'category': 'books'},
            {'name': '1984', 'desc': 'Культовый роман', 'price': 750, 'category': 'books'},
            {'name': 'Набор посуды', 'desc': 'Полный набор посуды', 'price': 5000, 'category': 'home-garden'},
            {'name': 'Пылесос', 'desc': 'Мощный пылесос', 'price': 25000, 'category': 'home-garden'},
            {'name': 'Велосипед', 'desc': 'Горный велосипед', 'price': 35000, 'category': 'sports'},
            {'name': 'Конструктор', 'desc': 'Большой конструктор', 'price': 5000, 'category': 'toys'},
        ]

        for i, p_data in enumerate(products_data):
            category = Category.objects.get(slug=p_data['category'])
            Product.objects.create(
                name=p_data['name'] if i < len(products_data) else f"{p_data['name']} {i+1}",
                description=p_data['desc'],
                price=p_data['price'] + random.randint(-500, 500),
                category=category,
                is_active=True
            )
            self.stdout.write(f'  ✅ Создан товар: {p_data["name"]}')

        self.stdout.write(self.style.SUCCESS(f'✅ Создано {len(products_data)} товаров!'))
