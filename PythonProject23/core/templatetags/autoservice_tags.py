from django import template
from core.models import Order

register = template.Library()

@register.simple_tag
def total_orders():
    return Order.objects.count()

@register.filter
def rubles(value):
    try:
        return f"{float(value):.2f} ₽"
    except (ValueError, TypeError):
        return value