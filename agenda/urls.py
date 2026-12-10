from django.contrib import admin
from django.urls import path
from .views import EventListView, EventDetailView, EventCreateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('formulario/', EventCreateView.as_view()),
    path('eventos/', EventListView.as_view()),
    path('eventos/<int:pk>/', EventDetailView.as_view()),
]