from django.contrib import admin

from .models import Category, Event, Organizer

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)

@admin.register(Organizer)
class OrganizerAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'category')
    list_filter = ('category', 'date')
    search_fields = ('title', 'description')
