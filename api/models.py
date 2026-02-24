from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.
class User(AbstractUser):
    """
    Пользователь с ролью.
    AbstractUser - встроенный пользователь Django, мы его расширяем.
    """
    ROLE_CHOICES = [
        ('admin', 'Администратор'),
        ('manager', 'Менеджер'),
        ('client', 'Клиент'),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='client',
        verbose_name='Роль'
    )

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'


class Product(models.Model):
    """Товар (обувь)"""

    sku = models.CharField(
        max_length=20,
        unique=True,
        verbose_name='Артикул'
    )

    name = models.CharField(
        max_length=200,
        verbose_name='Наименование'
    )

    unit = models.CharField(
        max_length=20,
        default='шт.',
        verbose_name='Единица измерения'
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Цена'
    )

    supplier = models.CharField(
        max_length=100,
        verbose_name='Поставщик'
    )

    manufacturer = models.CharField(
        max_length=100,
        verbose_name='Производитель'
    )

    category = models.CharField(
        max_length=100,
        verbose_name='Категория'
    )

    discount = models.IntegerField(
        default=0,
        verbose_name='Скидка %'
    )

    quantity = models.IntegerField(
        default=0,
        verbose_name='Количество на складе'
    )

    description = models.TextField(
        blank=True,
        verbose_name='Описание'
    )

    photo = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True,
        verbose_name='Фото'
    )

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'

    def __str__(self):
        return f"{self.sku} — {self.name}"

    def get_discounted_price(self):
        """Цена со скидкой"""
        return self.price * (100 - self.discount) / 100


class PickupPoint(models.Model):
    """Пункт выдачи"""

    postal_code = models.CharField(
        max_length=10,
        verbose_name='Индекс'
    )

    city = models.CharField(
        max_length=100,
        verbose_name='Город'
    )

    street = models.CharField(
        max_length=200,
        verbose_name='Улица'
    )

    house = models.CharField(
        max_length=20,
        verbose_name='Дом'
    )

    class Meta:
        verbose_name = 'Пункт выдачи'
        verbose_name_plural = 'Пункты выдачи'

    def __str__(self):
        return f"{self.city}, {self.street}, {self.house}"


class Order(models.Model):
    """Заказ"""

    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('completed', 'Завершен'),
    ]

    order_number = models.CharField(
        max_length=20,
        unique=True,
        verbose_name='Номер заказа'
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name='Товар'
    )

    order_date = models.DateField(
        verbose_name='Дата заказа'
    )

    delivery_date = models.DateField(
        verbose_name='Дата доставки'
    )

    pickup_point = models.ForeignKey(
        PickupPoint,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name='Пункт выдачи'
    )

    client = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Клиент'
    )

    pickup_code = models.CharField(
        max_length=10,
        verbose_name='Код получения'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new',
        verbose_name='Статус'
    )

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'

    def __str__(self):
        return f"Заказ {self.order_number}"
