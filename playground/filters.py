import django_filters
from .models import Product , Tag
from django import forms

class ProductFilter(django_filters.FilterSet):
    # Dropdown for Product Name
    name = django_filters.ChoiceFilter(
        label='Product Name',
        choices=lambda: [(p.name, p.name) for p in Product.objects.all()],
        empty_label='All Products'
    )

    # Optional dropdown for Price
    price = django_filters.ChoiceFilter(
        label='Price',
        choices=lambda: [(p.price, p.price) for p in Product.objects.all().distinct()],
        empty_label='All Prices'
    )
    tags = django_filters.ModelChoiceFilter(
        queryset=Tag.objects.all(),
        widget=forms.Select(attrs={'id': 'id_tags', 'class': 'form-select'}),
        label='Tags'
    )

    class Meta:
        model = Product
        fields = ['name', 'price', 'description', 'created_at', 'tags']
