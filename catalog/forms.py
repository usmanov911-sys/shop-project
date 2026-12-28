from django.core.files.images import get_image_dimensions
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


    def clean_image(self):
        """Валидация изображения: формат JPEG/PNG и размер не более 5 МБ"""
        image = self.cleaned_data.get('image')

        if image:
            # Проверка формата
            valid_formats = ['image/jpeg', 'image/png']
            if image.content_type not in valid_formats:
                raise ValidationError(
                    'Недопустимый формат файла. Разрешены только JPEG и PNG.'
                )

            # Проверка размера (5 МБ = 5 * 1024 * 1024 байт)
            max_size = 5 * 1024 * 1024
            if image.size > max_size:
                raise ValidationError(
                    f'Размер файла не должен превышать 5 МБ. Текущий размер: {image.size / (1024 * 1024):.2f} МБ.'
                )

        return image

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

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Стилизация текстовых полей
        self.fields['name'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Введите наименование товара',
        })
        self.fields['description'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Введите описание товара',
        })

        # Стилизация числового поля
        self.fields['price'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Цена в рублях',
            'min': '0',
        })

        # Стилизация select
        self.fields['category'].widget.attrs.update({
            'class': 'form-select',
        })

        # Стилизация поля загрузки файла
        self.fields['image'].widget.attrs.update({
            'class': 'form-control',
            'accept': 'image/jpeg,image/png',
        })

