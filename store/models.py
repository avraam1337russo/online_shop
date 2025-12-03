
"""
Модели данных для интернет-магазина одежды
Этот файл определяет структуру базы данных
"""

from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    """
    Модель категории товаров (например: Женщинам, Мужчинам, Аксессуары)
    """
    name = models.CharField(max_length=200, verbose_name='Название')
    slug = models.SlugField(unique=True, verbose_name='URL-имя')
    image = models.ImageField(upload_to='categories/', blank=True, verbose_name='Изображение')

    class Meta:
        verbose_name_plural = 'Категории'
        verbose_name = 'Категория'
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        # Автоматически создаём slug из названия, если его нет
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Brand(models.Model):
    """
    Модель бренда (например: Gucci, Prada, Versace)
    """
    name = models.CharField(max_length=200, verbose_name='Название')
    slug = models.SlugField(unique=True, verbose_name='URL-имя')
    logo = models.ImageField(upload_to='brands/', blank=True, verbose_name='Логотип')

    class Meta:
        verbose_name_plural = 'Бренды'
        verbose_name = 'Бренд'
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Product(models.Model):
    """
    Основная модель товара
    """
    SIZE_CHOICES = [
        ('XS', 'Extra Small'),
        ('S', 'Small'),
        ('M', 'Medium'),
        ('L', 'Large'),
        ('XL', 'Extra Large'),
        ('XXL', '2X Large'),
    ]

    # Основная информация
    name = models.CharField(max_length=300, verbose_name='Название')
    slug = models.SlugField(unique=True, verbose_name='URL-имя')
    description = models.TextField(verbose_name='Описание')

    # Цены
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена'
    )
    old_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name='Старая цена')

    # Связи с другими моделями
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name='Категория')
    brand = models.ForeignKey(Brand,on_delete=models.CASCADE,related_name='products', verbose_name='Бренд')

    # Изображение
    image = models.ImageField(upload_to='products/', verbose_name='Главное изображение')

    # Статусы
    is_featured = models.BooleanField(default=False, verbose_name='Избранный товар')
    in_stock = models.BooleanField(default=True, verbose_name='В наличии')

    # Характеристики
    available_sizes = models.JSONField(
        default=list,
        verbose_name='Доступные размеры',
        help_text='Список размеров в формате: ["S", "M", "L"]'
    )
    color = models.CharField(max_length=50, verbose_name='Цвет')
    material = models.CharField(max_length=200, blank=True, verbose_name='Материал')

    # Временные метки
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')

    class Meta:
        verbose_name_plural = 'Товары' # admin panel name
        verbose_name = 'Товар'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    @property
    def discount_percentage(self):
        """
        Вычисляет процент скидки
        """
        if self.old_price and self.old_price > self.price:
            return int((1 - self.price / self.old_price) * 100)
        return 0


class ProductImage(models.Model):
    """
    Дополнительные изображения товара (галерея)
    """
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='images',
        verbose_name='Товар'
    )
    image = models.ImageField(upload_to='products/gallery/', verbose_name='Изображение')
    order = models.IntegerField(default=0, verbose_name='Порядок')

    class Meta:
        verbose_name_plural = 'Изображения товаров'
        verbose_name = 'Изображение товара'
        ordering = ['order']

    def __str__(self):
        return f"{self.product.name} - Изображение {self.order}"


# ПРИМЕР ИСПОЛЬЗОВАНИЯ В DJANGO SHELL:
"""
# Создание категории
category = Category.objects.create(name='Женщинам')

# Создание бренда
brand = Brand.objects.create(name='Gucci')

# Создание товара
product = Product.objects.create(
    name='Элегантное платье',
    description='Роскошное платье от Gucci',
    price=45000,
    old_price=65000,
    category=category,
    brand=brand,
    color='Черный',
    available_sizes=['S', 'M', 'L'],
    is_featured=True
)

# Добавление дополнительного изображения
ProductImage.objects.create(
    product=product,
    image='path/to/image.jpg',
    order=1
)
"""