# app_blog/models.py
# Визначення моделей даних блогу; кожен клас відповідає окремій таблиці у базі даних

from django.db import models
from django.utils import timezone
from django.urls import reverse


class Category(models.Model):
    """Модель категорії для групування статей блогу."""

    # CharField — рядкове поле з обмеженням довжини (VARCHAR у БД)
    category = models.CharField(
        'Категорія',
        max_length=250,
        help_text='Максимум 250 символів',
    )

    class Meta:
        verbose_name = 'Категорія для новини'
        verbose_name_plural = 'Категорії для новин'

    def __str__(self):
        # рядкове представлення об'єкта — відображається в адмін-панелі та формах
        return self.category


class Article(models.Model):
    """Модель статті блогу з усіма необхідними полями."""

    # заголовок статті — обов'язкове рядкове поле
    title = models.CharField('Заголовок', max_length=250, help_text='Максимум 250 символів')
    # опис/тіло статті — може бути порожнім (blank=True дозволяє пусте значення у формі)
    description = models.TextField(blank=True, verbose_name='Опис')
    # дата публікації — за замовчуванням встановлюється поточний час
    pub_date = models.DateTimeField('Дата публікації', default=timezone.now)
    # slug — унікальний рядок-ідентифікатор для URL; unique_for_date гарантує унікальність у межах дня
    slug = models.SlugField('Слаг', unique_for_date='pub_date')
    # прапорець відображення на головній сторінці
    main_page = models.BooleanField('Головна', default=False, help_text='Показувати на головній')
    # зовнішній ключ до категорії; null=True дозволяє зберегти статтю без категорії
    category = models.ForeignKey(
        Category,
        related_name='articles',
        blank=True,
        null=True,
        verbose_name='Категорія',
        on_delete=models.CASCADE,  # при видаленні категорії — каскадне видалення статей
    )

    objects = models.Manager()

    class Meta:
        ordering = ['-pub_date']  # сортування від найновіших до найстаріших
        verbose_name = 'Стаття'
        verbose_name_plural = 'Статті'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        """Повертає канонічну URL-адресу сторінки конкретної статті."""
        return reverse('news-detail', kwargs={
            'year': self.pub_date.strftime('%Y'),
            'month': self.pub_date.strftime('%m'),
            'day': self.pub_date.strftime('%d'),
            'slug': self.slug,
        })


class ArticleImage(models.Model):
    """Модель зображення, прив'язаного до статті (відношення один-до-багатьох)."""

    # зовнішній ключ до статті — при видаленні статті видаляються і всі її фото
    article = models.ForeignKey(
        Article,
        verbose_name='Стаття',
        related_name='images',
        on_delete=models.CASCADE,
    )
    # ImageField зберігає файл на диску, а в БД — лише шлях до нього; вимагає Pillow
    image = models.ImageField('Фото', upload_to='photos')
    # необов'язковий підпис до фотографії
    title = models.CharField('Заголовок', max_length=250, help_text='Максимум 250 символів', blank=True)

    class Meta:
        verbose_name = 'Фото для статті'
        verbose_name_plural = 'Фото для статей'

    def __str__(self):
        return self.title

    def filename(self):
        # повертає лише ім'я файлу без шляху до директорії
        return self.image.name.rsplit('/', 1)[-1]
