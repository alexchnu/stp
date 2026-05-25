# app_blog/admin.py
# Реєстрація моделей в адміністративній панелі Django з налаштуванням відображення

from django.contrib import admin
from .models import Category, Article, ArticleImage


class ArticleImageInline(admin.TabularInline):
    """Інлайн-форма для додавання зображень безпосередньо зі сторінки редагування статті."""

    model = ArticleImage
    extra = 1  # кількість порожніх рядків для нових зображень


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Налаштування відображення категорій в адмін-панелі."""

    # стовпці, що відображаються у списку категорій
    list_display = ('category',)
    # поля, за якими працює пошук в адмін-панелі
    search_fields = ('category',)


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    """Налаштування відображення статей в адмін-панелі."""

    # стовпці таблиці у списку статей
    list_display = ('title', 'pub_date', 'category', 'main_page')
    # фільтри у правій панелі
    list_filter = ('main_page', 'category', 'pub_date')
    # поля для текстового пошуку
    search_fields = ('title', 'description')
    # автоматичне заповнення slug на основі заголовку статті
    prepopulated_fields = {'slug': ('title',)}
    # навігація по датах публікації у верхній частині сторінки
    date_hierarchy = 'pub_date'
    # підключення інлайн-форми для зображень
    inlines = [ArticleImageInline]


@admin.register(ArticleImage)
class ArticleImageAdmin(admin.ModelAdmin):
    """Налаштування відображення зображень в адмін-панелі."""

    list_display = ('title', 'article')
