from django.contrib import admin
from .models import Channel, Category, Creator


@admin.register(Channel)
class ChannelAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'creator', 'category', 'featured')
    search_fields = ('title', 'slug')
    list_filter = ('category', 'featured')


admin.site.register(Category)
admin.site.register(Creator)
