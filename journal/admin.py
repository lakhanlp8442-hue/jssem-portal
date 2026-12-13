from django.contrib import admin
from .models import Volume, Issue, PublishedArticle


@admin.register(Volume)
class VolumeAdmin(admin.ModelAdmin):
    list_display = ('volume_number', 'year', 'is_active')


@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = ('volume', 'issue_number', 'month_name', 'is_current', 'published_date')
    list_filter = ('volume', 'is_current')


@admin.register(PublishedArticle)
class PublishedArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'authors', 'issue', 'discipline', 'doi', 'is_deleted')
    list_filter = ('discipline', 'issue', 'is_deleted')
    search_fields = ('title', 'authors', 'doi', 'keywords')