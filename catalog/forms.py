from django import forms
from django.core.exceptions import ValidationError
from .models import Product


# Константа со списком запрещённых слов
FORBIDDEN_WORDS = [
    'казино',
    'криптовалюта',
    'крипта',
    'биржа',
    'дешево',
    'бесплатно',
    'обман',
    'полиция',
    'радар',
]


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'image', 'category', 'price']
        widgets = {
            'name': forms.TextInput(),
            'description': forms.Textarea(attrs={'rows': 4}),
            'price': forms.NumberInput(),
            'category': forms.Select(),
            'image': forms.FileInput(),
        }
        labels = {
            'name': 'Наименование',
            'description': 'Описание',
            'image': 'Изображение',
            'category': 'Категория',
            'price': 'Цена',
        }

    def clean_name(self):
        """Валидация поля name на запрещённые слова"""
        name = self.cleaned_data.get('name', '')
        self._check_forbidden_words(name, 'name')
        return name

    def clean_price(self):
        """Валидация цены — не может быть отрицательной"""
        price = self.cleaned_data.get('price')
        if price is not None and price < 0:
            raise ValidationError('Цена продукта не может быть отрицательной. Введите значение больше или равное нулю.')
        return price

    def clean_description(self):
        """Валидация поля description на запрещённые слова"""
        description = self.cleaned_data.get('description', '')
        self._check_forbidden_words(description, 'description')
        return description

    def _check_forbidden_words(self, text, field_name):
        """Проверка текста на наличие запрещённых слов (регистр игнорируется)"""
        text_lower = text.lower()
        for word in FORBIDDEN_WORDS:
            if word.lower() in text_lower:
                raise ValidationError(
                    f'Поле "{self.fields[field_name].label}" содержит запрещённое слово: "{word}"'
                )
