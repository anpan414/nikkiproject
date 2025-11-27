from django.contrib import admin

# Register your models here.
from .models import Category, DiaryPost

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')
    list_display_links = ('id','title')

class DiaryPostAdmin(admin.ModelAdmin):
    list_display = ('id','title')
    list_display_links = ('id','title')

admin.site.register(Category, CategoryAdmin)
admin.site.register(DiaryPost, DiaryPostAdmin)
