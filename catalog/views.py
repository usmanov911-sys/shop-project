from django.shortcuts import render


def home(request):
    """Контроллер главной страницы."""
    return render(request, 'catalog/home.html')


def contacts(request):
    """Контроллер страницы контактов с обработкой формы."""
    message_sent = False

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Здесь можно добавить сохранение в БД или отправку email
        print(f"Новое сообщение от {name} ({email}): {message}")

        message_sent = True

    return render(request, 'catalog/contacts.html', {
        'message_sent': message_sent,
    })