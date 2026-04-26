from django import forms
from .models import Category, Product, Review


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name"]
        labels = {"name": "Название категории"}
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Смартфоны, Ноутбуки, ТВ..."}),
        }


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["category", "name", "description", "price", "image"]
        labels = {
            "category":    "Категория",
            "name":        "Название товара",
            "description": "Описание",
            "price":       "Цена (₸)",
            "image":       "Фото товара",
        }
        widgets = {
            "name":        forms.TextInput(attrs={"placeholder": "Samsung Galaxy S25..."}),
            "description": forms.Textarea(attrs={"placeholder": "Характеристики и особенности...", "rows": 4}),
            "price":       forms.NumberInput(attrs={"placeholder": "0", "min": "0"}),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["author", "rating", "text"]
        labels = {
            "author": "Ваше имя",
            "rating": "Оценка",
            "text":   "Текст отзыва",
        }
        widgets = {
            "author": forms.TextInput(attrs={"placeholder": "Имя..."}),
            "text":   forms.Textarea(attrs={"placeholder": "Поделитесь впечатлениями...", "rows": 4}),
            "rating": forms.Select(),
        }
