from django.contrib import admin
# Импортирую свою модель Article из файла models.py текущего приложения (обозначается точкой).
from .models import Article

# Создаю класс для кастомизации отображения модели Article в админке.
# Он должен наследоваться от admin.ModelAdmin.
class ArticleAdmin(admin.ModelAdmin):
    # list_display - это кортеж, содержащий имена полей, которые будут отображаться
    # в виде колонок на странице со списком объектов.
    # 'get_excerpt' - это имя моего собственного метода из модели.
    list_display = ('title', 'author', 'get_excerpt', 'created_date')

# Регистрирую модель Article в админ-панели.
# admin.site.register() - основная функция для регистрации.
# Первым аргументом передаю саму модель, вторым - класс с настройками отображения.
admin.site.register(Article, ArticleAdmin)
