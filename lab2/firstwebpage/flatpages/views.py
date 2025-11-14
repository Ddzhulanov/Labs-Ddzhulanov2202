# Импортирую функцию render из модуля django.shortcuts.
# render - это удобная функция, которая объединяет шаблон с контекстом и возвращает HttpResponse.
from django.shortcuts import render

# Импорт убрал, так как render сам создаст HttpResponse
# from django.http import HttpResponse

def home(request):
    # Теперь функция использует render.
    # 1-й аргумент - request, его нужно передавать всегда.
    # 2-й аргумент - путь к файлу шаблона.
    # render сам найдет шаблон, "отрисует" его и вернет готовый HttpResponse.
    # Альтернатива (более низкоуровневая):
    # from django.template import loader
    # template = loader.get_template('templates/index.html')
    # return HttpResponse(template.render({}, request))
    return render(request, 'templates/static_handler.html')
