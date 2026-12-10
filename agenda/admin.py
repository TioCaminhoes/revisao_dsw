from django.contrib import admin
from .models import Event
from .forms import EventForm

# Register your models here.

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'data', 'capacity', 'is_online', 'link')
    list_filter = ('is_online',)
    search_fields = ('title',)
    form = EventForm