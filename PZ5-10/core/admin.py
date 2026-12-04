from django.contrib import admin
from .models import Client, Car, Service, Order, OrderItem

@admin.action(description="Отметить как 'Выполненные'")
def mark_as_done(modeladmin, request, queryset):
    queryset.update(status='done')

@admin.action(description="Сбросить год выпуска на 2000")
def reset_year(modeladmin, request, queryset):
    queryset.update(year=2000)

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):

    list_display = ('brand', 'model', 'license_plate', 'get_client_name', 'year')

    list_filter = ('brand', 'year', 'client')

    search_fields = ('brand', 'model', 'license_plate', 'vin')

    ordering = ('-year', 'brand')

    list_select_related = ('client',)
    autocomplete_fields = ('client',)

    fieldsets = (
        ('Основная информация', {'fields': ('brand', 'model', 'year')}),
        ('Идентификация', {'fields': ('license_plate', 'vin')}),
        ('Владелец', {'fields': ('client',)}),
    )
    readonly_fields = ('year',)

    actions = [reset_year]

    @admin.display(description='Клиент')
    def get_client_name(self, obj):
        return obj.client.full_name


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'phone', 'email')
    search_fields = ('full_name', 'phone')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'car', 'status', 'total_sum', 'date_in')
    list_filter = ('status', 'date_in')
    search_fields = ('id', 'car__license_plate', 'car__brand')
    list_select_related = ('car',)
    actions = [mark_as_done]


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'norm_hours')
    search_fields = ('name',)


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'service', 'quantity')
    list_select_related = ('order', 'service')