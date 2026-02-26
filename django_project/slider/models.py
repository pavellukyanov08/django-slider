from django.db import models
from filer.fields.image import FilerImageField


class SliderItem(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name='Название',
    )
    image = FilerImageField(
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='slider_items',
        verbose_name='Фотография',
    )
    order = models.PositiveIntegerField(
        default=0,
        db_index=True,
        verbose_name='Порядок',
    )

    class Meta:
        verbose_name = 'Элемент слайдера'
        verbose_name_plural = 'Элементы слайдера'
        ordering = ['order']

    def __str__(self):
        return self.title
