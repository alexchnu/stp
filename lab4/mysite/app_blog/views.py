# app_blog/views.py
# Класові відображення для обробки HTTP GET-запитів та повернення HTML-відповідей

from django.shortcuts import render, get_object_or_404
from django.views.generic import View
from .models import Article


class HomePageView(View):
    """Відображення головної сторінки — виводить список статей, позначених для головної."""

    def get(self, request):
        # вибираємо лише статті з main_page=True та одразу завантажуємо пов'язані категорії
        # select_related('category') уникає зайвих запитів до БД (JOIN замість N+1)
        articles = Article.objects.filter(main_page=True).select_related('category')
        return render(request, 'index.html', {'articles': articles})


class ArticleDetailView(View):
    """Відображення сторінки окремої статті — шукає за датою публікації та slug-ом."""

    def get(self, request, year, month, day, slug):
        # get_object_or_404 автоматично повертає HTTP 404, якщо стаття не знайдена
        article = get_object_or_404(
            Article,
            pub_date__year=year,    # фільтрація за роком
            pub_date__month=month,  # фільтрація за місяцем
            pub_date__day=day,      # фільтрація за днем
            slug=slug,              # унікальний рядок-ідентифікатор статті
        )
        return render(request, 'article.html', {'article': article})
