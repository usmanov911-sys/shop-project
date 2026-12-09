from django.core.management.base import BaseCommand
from django.core.management import call_command
from catalog.models import Category, Product


class Command(BaseCommand):
    help = 'Load test data for Category and Product models'

    def handle(self, *args, **kwargs):
        # Удаляем существующие данные
        self.stdout.write('Deleting existing data...')
        Product.objects.all().delete()
        Category.objects.all().delete()

        # Загружаем данные из фикстуры
        self.stdout.write('Loading data from fixture...')
        call_command('loaddata', 'fixtures/catalog_data.json')

        self.stdout.write(self.style.SUCCESS('Successfully loaded test data'))