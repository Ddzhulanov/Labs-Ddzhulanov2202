from django.contrib import admin
from django.urls import path
# Импортирую файл views из моего приложения articles
from articles import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # Добавляю новый маршрут.
    # '' - пустая строка означает главную страницу сайта (корень).
    # views.archive - функция-представление, которая будет обрабатывать запрос.
    # name='archive' - имя для этого маршрута, полезно для использования в шаблонах.
    path('', views.archive, name='archive'),
]
