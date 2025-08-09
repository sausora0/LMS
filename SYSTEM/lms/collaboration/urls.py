from django.urls import path
from . import views

app_name = 'collaboration'

urlpatterns = [
    path('messages/', views.messages_view, name='messages'),
    path('announcements/', views.announcements_view, name='announcements'),
    path('reports/', views.reports_view, name='reports'),
]
