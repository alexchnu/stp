# app_blog/urls.py
# URL-маршрути аплікації: головна сторінка та сторінка окремої статті

from django.urls import path, re_path
from app_blog import views

urlpatterns = [
    # головна сторінка — список статей для головної
    path('', views.HomePageView.as_view(), name='home'),

    # сторінка окремої статті; URL містить дату публікації та унікальний slug
    # приклад: /2024/05/15/moia-persha-stattia/
    re_path(
        # (?P<year>\d{4})  — рівно 4 цифри року, іменована група 'year'
        # (?P<month>\d{2}) — рівно 2 цифри місяця, іменована група 'month'
        # (?P<day>\d{2})   — рівно 2 цифри дня, іменована група 'day'
        # (?P<slug>[-\w]+) — рядок з літер, цифр та дефісів, іменована група 'slug'
        r'^(?P<year>\d{4})/(?P<month>\d{2})/(?P<day>\d{2})/(?P<slug>[-\w]+)/$',
        views.ArticleDetailView.as_view(),
        name='news-detail',
    ),
]
