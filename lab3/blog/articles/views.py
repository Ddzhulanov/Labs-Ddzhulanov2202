from django.shortcuts import render
# Импортирую свою модель Article из файла models.py
from .models import Article

# Создаю функцию-представление 'archive'. Она будет вызываться, когда пользователь зайдет на определенный URL.
def archive(request):
    # Article.objects.all() - это запрос к базе данных через ORM Django.
    # Он получает ВСЕ записи (объекты) из таблицы, соответствующей модели Article.
    # Результат - это специальный итерируемый объект QuerySet.
    all_articles = Article.objects.all()
    
    # Я использую функцию render для отрисовки шаблона.
    # 1. request - обязательный первый аргумент.
    # 2. 'archive.html' - путь к шаблону. Django автоматически будет искать его в папках 'templates'.
    # 3. {"posts": all_articles} - это словарь, который называется "контекст".
    #    Ключ "posts" - это имя переменной, которая станет доступна в шаблоне.
    #    Значение all_articles - это данные (мой список статей), которые я передаю в шаблон.
    context = {"posts": all_articles}
    
    return render(request, 'archive.html', context)
