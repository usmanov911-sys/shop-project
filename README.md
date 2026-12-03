# Интернет-магазин Shop Project

## Описание
Учебный проект интернет-магазина, создаваемый в рамках курса по Django.
Проект будет дорабатываться на каждом уроке.

## Технологии
- Python 3.12+
- Django 5.x
- Bootstrap 5
- SQLite

## Установка и запуск

1. Клонируйте репозиторий:
```bash
git clone <url-репозитория>
cd shop-project
```
## Создайте виртуальное окружение:
```bash
python3 -m venv .venvsource .venv/bin/activate
```
## Установите зависимости:
```bash
pip install -r requirements.txt
``````
## Примените миграции:
```bash
python manage.py migrate
```
## Запустите сервер:
```bash
python manage.py runserver
```
## Откройте в браузере: http://127.0.0.1:8000/
### Структура проекта

config/ — настройки проекта Django
catalog/ — приложение каталога товаров
templates/ — HTML-шаблоны
static/ — статические файлы (CSS, JS, изображения)
## Автор

Артур Усманов