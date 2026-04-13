from django.contrib import admin
from .models import Channel, Category, Creator, Review


@admin.register(Channel)
class ChannelAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'creator', 'category', 'featured')
    search_fields = ('title', 'slug')
    list_filter = ('category', 'featured')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name', 'slug')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('channel', 'user', 'rating', 'created_at')
    search_fields = ('channel__title', 'user__username')
    list_filter = ('rating', 'created_at')


admin.site.register(Creator)
