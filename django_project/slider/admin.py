from django.contrib import admin
from django.utils.html import format_html
from adminsortable2.admin import SortableAdminMixin
from easy_thumbnails.files import get_thumbnailer

from .models import SliderItem


@admin.register(SliderItem)
class SliderItemAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ('order_display', 'thumbnail_preview', 'title')
    list_display_links = ('title',)
    search_fields = ('title',)

    def thumbnail_preview(self, obj):
        if obj.image:
            try:
                thumbnailer = get_thumbnailer(obj.image)
                thumb = thumbnailer.get_thumbnail({'size': (80, 60), 'crop': True})
                return format_html(
                    '<img src="{}" width="80" height="60" style="object-fit:cover;border-radius:4px;" />',
                    thumb.url,
                )
            except Exception:
                if obj.image.url:
                    return format_html(
                        '<img src="{}" width="80" height="60" style="object-fit:cover;border-radius:4px;" />',
                        obj.image.url,
                    )
        return '—'

    thumbnail_preview.short_description = 'Фото'
    thumbnail_preview.allow_tags = True

    def order_display(self, obj):
        return obj.order

    order_display.short_description = '#'
    order_display.admin_order_field = 'order'
