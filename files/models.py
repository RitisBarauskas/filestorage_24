from django.contrib.auth import get_user_model
from django.db.models import Model, BooleanField, ForeignKey, ManyToManyField, CASCADE, CharField, SlugField, TextField

User = get_user_model()


class NameSlugAbstractModel(Model):
    name = CharField(verbose_name='Название', max_length=100)
    slug = SlugField(verbose_name='Слаг', max_length=100, unique=True)

    class Meta:
        abstract = True
        ordering = ['name']

    def __str__(self):
        return self.name


class Category(NameSlugAbstractModel):

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


class Tag(NameSlugAbstractModel):
    color = CharField(verbose_name='Цвет', max_length=7, default='#FF0000')

    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'

    def __str__(self):
        return f"{self.name} ({self.color})"


class Metadata(Model):
    name = CharField(verbose_name='Название', max_length=100)
    category = ForeignKey(Category, verbose_name='Категория', on_delete=CASCADE, related_name='metadata')
    is_public = BooleanField(verbose_name='Публичный', default=False)
    user = ForeignKey(User, verbose_name='Пользователь', on_delete=CASCADE, related_name='metadata')
    tags = ManyToManyField(Tag, verbose_name='Теги', blank=True, related_name='metadata')
    description = TextField(verbose_name='Описание', max_length=1000, blank=True)

    class Meta:
        verbose_name = 'Метаданные'
        verbose_name_plural = 'Метаданные'
        ordering = ['name']

    def __str__(self):
        return self.name
