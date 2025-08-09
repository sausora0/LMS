from django.urls import path
from . import views

app_name = 'academics'

urlpatterns = [
    path('classes/', views.classes_list, name='classes'),
    path('grades/', views.grades_view, name='grades'),
    path('attendance/', views.attendance_view, name='attendance'),
    path('assignments/', views.assignments_view, name='assignments'),
    path('class/<int:class_id>/', views.class_detail, name='class_detail'),
]
