from django.shortcuts import render, get_object_or_404, redirect
from .models import Car, Order, OrderItem, Service
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy

def index(request):
    return render(request, 'core/index.html')

class CarListView(ListView):
    model = Car
    template_name = 'core/car_list.html'
    context_object_name = 'cars'


class CarDetailView(DetailView):
    model = Car
    template_name = 'core/car_detail.html'
    context_object_name = 'car'

def order_list(request):
    status = request.GET.get('status', '')
    orders = Order.objects.all()
    if status:
        orders = orders.filter(status=status)
    return render(request, 'core/order_list.html', {'orders': orders, 'current_status': status})


class OrderCreateView(CreateView):
    model = Order
    template_name = 'core/order_form.html'
    fields = ['car', 'status', 'total_sum']
    success_url = reverse_lazy('order_list')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        for field in form.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
        return form