# app_blog/urls.py
# URL-маршрути аплікації app_blog; підключаються з кореневого mysite/urls.py через include()

from django.urls import path
from app_blog import views

urlpatterns = [
    # головна сторінка сайту — порожній рядок відповідає кореневій адресі /
    path('', views.HomePageView.as_view(), name='home'),
]
