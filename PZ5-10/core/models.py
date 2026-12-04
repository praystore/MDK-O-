from django.db import models
from django.urls import reverse

class Client(models.Model):
    full_name = models.CharField('ФИО', max_length=200)
    phone = models.CharField('Телефон', max_length=20)
    email = models.EmailField('Email', blank=True, null=True)
    def __str__(self): return self.full_name
    class Meta: verbose_name = 'Клиент'; verbose_name_plural = 'Клиенты'

class Car(models.Model):
    brand = models.CharField('Марка', max_length=50)
    model = models.CharField('Модель', max_length=50)
    year = models.IntegerField('Год')
    license_plate = models.CharField('Госномер', max_length=15)
    vin = models.CharField('VIN', max_length=17, unique=True)
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='cars', verbose_name='Клиент')
    def __str__(self): return f"{self.brand} {self.model} ({self.license_plate})"
    def get_absolute_url(self): return reverse('car_detail', args=[str(self.pk)])
    class Meta: verbose_name = 'Автомобиль'; verbose_name_plural = 'Автомобили'

class Service(models.Model):
    name = models.CharField('Название', max_length=200)
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2)
    norm_hours = models.DecimalField('Нормо-часы', max_digits=5, decimal_places=2)
    def __str__(self): return self.name
    class Meta: verbose_name = 'Услуга'; verbose_name_plural = 'Услуги'

class Order(models.Model):
    STATUS_CHOICES = [('new', 'Новый'), ('in_progress', 'В работе'), ('done', 'Выполнен')]
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='orders', verbose_name='Автомобиль')
    date_in = models.DateTimeField('Дата приёма', auto_now_add=True)
    date_out = models.DateTimeField('Дата выдачи', null=True, blank=True)
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='new')
    total_sum = models.DecimalField('Сумма', max_digits=10, decimal_places=2, default=0)
    def __str__(self): return f"Заказ №{self.id} - {self.car}"
    class Meta: verbose_name = 'Заказ-наряд'; verbose_name_plural = 'Заказ-наряды'

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name='Заказ')
    service = models.ForeignKey(Service, on_delete=models.PROTECT, verbose_name='Услуга')
    quantity = models.PositiveIntegerField('Количество', default=1)
    def __str__(self): return f"{self.service.name} для {self.order}"
    class Meta: verbose_name = 'Позиция заказа'; verbose_name_plural = 'Позиции заказов'