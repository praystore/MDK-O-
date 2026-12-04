from django import forms
from .models import Order
from django.core.exceptions import ValidationError

class OrderFilterForm(forms.Form):
    q = forms.CharField(label='Поиск', required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Марка, модель или клиент'}))
    status = forms.ChoiceField(label='Статус', required=False, choices=[('', 'Все')] + Order.STATUS_CHOICES, widget=forms.Select(attrs={'class': 'form-select'}))
    date_from = forms.DateField(label='Дата с', required=False, widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))
    date_to = forms.DateField(label='Дата по', required=False, widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['car', 'status', 'total_sum', 'date_out']
        widgets = {
            'car': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'total_sum': forms.NumberInput(attrs={'class': 'form-control'}),
            'date_out': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
    def clean(self):
        cleaned_data = super().clean()
        total_sum = cleaned_data.get('total_sum')
        status = cleaned_data.get('status')
        if status == 'done' and total_sum is not None and total_sum <= 0:
            raise ValidationError("Для выполненного заказа сумма должна быть больше нуля.")
        return cleaned_data