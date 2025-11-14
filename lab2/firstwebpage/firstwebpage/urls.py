from django.contrib import admin #из модуля django.contrib импортируется класс admin
from django.urls import path #из модуля django.urls импортируется класс path
from flatpages import views # иморирую файл views.py

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('hello/', views.home, name='hello'), #создал новый путь hello, который ссылается на функцию-представление home из файла views
]
