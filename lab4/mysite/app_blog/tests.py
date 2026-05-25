# app_blog/tests.py
# Модульні тести для перевірки коректності відображень HomePageView та ArticleDetailView

import datetime
from django.test import TestCase, Client
from django.urls import reverse
from django.utils import timezone
from .models import Article, Category


class HomePageViewTest(TestCase):
    """Тести для відображення головної сторінки."""

    def setUp(self):
        # setUp виконується перед кожним тестом — створюємо тестові дані у тимчасовій БД
        self.client = Client()
        self.category = Category.objects.create(category='Тест')
        self.article = Article.objects.create(
            title='Тестова стаття',
            description='Опис тестової статті',
            slug='testova-stattia',
            main_page=True,
            category=self.category,
        )

    def test_home_page_returns_200(self):
        # перевіряємо, що головна сторінка повертає HTTP-статус 200 (OK)
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_home_page_uses_correct_template(self):
        # перевіряємо, що відображення використовує правильний шаблон
        response = self.client.get(reverse('home'))
        self.assertTemplateUsed(response, 'index.html')

    def test_home_page_shows_main_page_articles(self):
        # стаття з main_page=True повинна відображатись на головній сторінці
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'Тестова стаття')

    def test_home_page_hides_non_main_articles(self):
        # стаття з main_page=False не повинна потрапляти на головну сторінку
        Article.objects.create(
            title='Прихована стаття',
            slug='pryhована-stattia',
            main_page=False,
        )
        response = self.client.get(reverse('home'))
        self.assertNotContains(response, 'Прихована стаття')


class ArticleDetailViewTest(TestCase):
    """Тести для відображення сторінки окремої статті."""

    def setUp(self):
        self.client = Client()
        # створюємо статтю з фіксованою датою для передбачуваної URL-адреси у тестах
        self.article = Article.objects.create(
            title='Деталі статті',
            description='Повний текст',
            slug='detali-statti',
            main_page=True,
            pub_date=datetime.datetime(2024, 5, 15, tzinfo=datetime.timezone.utc),
        )

    def test_detail_page_returns_200(self):
        # перевіряємо успішне отримання сторінки існуючої статті
        url = reverse('news-detail', kwargs={
            'year': '2024', 'month': '05', 'day': '15', 'slug': 'detali-statti',
        })
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_detail_page_uses_correct_template(self):
        # перевіряємо використання шаблону article.html для сторінки статті
        url = reverse('news-detail', kwargs={
            'year': '2024', 'month': '05', 'day': '15', 'slug': 'detali-statti',
        })
        response = self.client.get(url)
        self.assertTemplateUsed(response, 'article.html')

    def test_detail_page_shows_article_content(self):
        # сторінка статті повинна відображати заголовок та опис
        url = reverse('news-detail', kwargs={
            'year': '2024', 'month': '05', 'day': '15', 'slug': 'detali-statti',
        })
        response = self.client.get(url)
        self.assertContains(response, 'Деталі статті')
        self.assertContains(response, 'Повний текст')

    def test_detail_page_404_on_missing(self):
        # запит до неіснуючої статті повинен повертати HTTP-статус 404
        url = reverse('news-detail', kwargs={
            'year': '2024', 'month': '01', 'day': '01', 'slug': 'ne-isnuie',
        })
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)
