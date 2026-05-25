# app_blog/views.py
# Відображення (views) аплікації blog — обробляють HTTP-запити та повертають HTML-відповіді

from django.shortcuts import render
from django.views.generic import TemplateView


class HomePageView(TemplateView):
    """Відображення головної сторінки блогу."""

    def get(self, request, **kwargs):
        # повертаємо відрендерений шаблон index.html без додаткового контексту
        return render(request, 'index.html', context=None)
