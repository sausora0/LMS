from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Class, Grade, Attendance, Assignment

@login_required
def classes_list(request):
    if request.user.user_type == 'student':
        classes = Class.objects.filter(enrollment__student__user=request.user)
    elif request.user.user_type == 'teacher':
        classes = Class.objects.filter(teacher__user=request.user)
    else:
        classes = Class.objects.none()
    
    return render(request, 'academics/classes.html', {'classes': classes})

@login_required
def grades_view(request):
    if request.user.user_type == 'student':
        grades = Grade.objects.filter(student__user=request.user).select_related('assignment')
    else:
        grades = Grade.objects.none()
    
    return render(request, 'academics/grades.html', {'grades': grades})

@login_required
def attendance_view(request):
    if request.user.user_type == 'student':
        attendance = Attendance.objects.filter(student__user=request.user)
    else:
        attendance = Attendance.objects.none()
    
    return render(request, 'academics/attendance.html', {'attendance': attendance})

@login_required
def assignments_view(request):
    assignments = Assignment.objects.all()
    return render(request, 'academics/assignments.html', {'assignments': assignments})

@login_required
def class_detail(request, class_id):
    class_obj = get_object_or_404(Class, id=class_id)
    return render(request, 'academics/class_detail.html', {'class': class_obj})
