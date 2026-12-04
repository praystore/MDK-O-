from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Car, Order
from .forms import OrderFilterForm, OrderForm

def index(request):
    return render(request, 'core/index.html')

class CarListView(ListView):
    model = Car
    template_name = 'core/car_list.html'
    context_object_name = 'cars'
    def get_queryset(self):
        return Car.objects.select_related('client').all()

class CarDetailView(DetailView):
    model = Car
    template_name = 'core/car_detail.html'
    context_object_name = 'car'
    def get_queryset(self):
        return Car.objects.select_related('client').prefetch_related('orders')

def order_list(request):
    orders = Order.objects.select_related('car', 'car__client').all()
    form = OrderFilterForm(request.GET or None)
    if form.is_valid():
        q = form.cleaned_data.get('q')
        status = form.cleaned_data.get('status')
        date_from = form.cleaned_data.get('date_from')
        date_to = form.cleaned_data.get('date_to')
        if q:
            orders = orders.filter(Q(car__brand__icontains=q) | Q(car__model__icontains=q) | Q(car__client__full_name__icontains=q))
        if status: orders = orders.filter(status=status)
        if date_from: orders = orders.filter(date_in__gte=date_from)
        if date_to: orders = orders.filter(date_in__lte=date_to)
    paginator = Paginator(orders, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    context = {'orders': page_obj, 'form': form, 'page_obj': page_obj, 'is_paginated': page_obj.has_other_pages(), 'current_status': request.GET.get('status', '')}
    return render(request, 'core/order_list.html', context)

class OrderCreateView(CreateView):
    model = Order
    form_class = OrderForm
    template_name = 'core/order_form.html'
    success_url = reverse_lazy('order_list')
    def form_valid(self, form):
        messages.success(self.request, "Заказ-наряд успешно создан!")
        return super().form_valid(form)

class OrderUpdateView(UpdateView):
    model = Order
    form_class = OrderForm
    template_name = 'core/order_form.html'
    success_url = reverse_lazy('order_list')
    def form_valid(self, form):
        messages.success(self.request, "Заказ-наряд обновлён!")
        return super().form_valid(form)

class OrderDeleteView(DeleteView):
    model = Order
    template_name = 'core/order_confirm_delete.html'
    success_url = reverse_lazy('order_list')
    def form_valid(self, form):
        messages.success(self.request, "Заказ-наряд удалён!")
        return super().form_valid(form)