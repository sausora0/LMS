from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.db.models import Avg, Count
from academics.models import Class, Grade, Attendance, Assignment
from collaboration.models import Announcement, Message
from .models import StudentProfile, TeacherProfile, ParentProfile

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid credentials')
    
    return render(request, 'core/login.html')

@login_required
def dashboard(request):
    user = request.user
    context = {'user': user}
    
    # Get recent announcements
    recent_announcements = Announcement.objects.filter(
        audience__in=['all', user.user_type]
    )[:5]
    context['announcements'] = recent_announcements
    
    # Get unread messages
    unread_messages = Message.objects.filter(recipient=user, is_read=False)[:5]
    context['unread_messages'] = unread_messages
    
    if user.user_type == 'student':
        try:
            profile = user.studentprofile
            enrollments = profile.enrollment_set.filter(status='active')
            
            # Calculate current GPA
            recent_grades = Grade.objects.filter(student=profile).select_related('assignment')
            avg_score = recent_grades.aggregate(Avg('score'))['score__avg'] or 0
            
            # Get attendance rate
            total_classes = Attendance.objects.filter(student=profile).count()
            present_classes = Attendance.objects.filter(
                student=profile, status__in=['present', 'late']
            ).count()
            attendance_rate = (present_classes / total_classes * 100) if total_classes > 0 else 100
            
            context.update({
                'profile': profile,
                'enrollments': enrollments,
                'avg_score': round(avg_score, 2),
                'attendance_rate': round(attendance_rate, 2),
                'recent_grades': recent_grades[:5]
            })
            
        except StudentProfile.DoesNotExist:
            messages.warning(request, 'Student profile not found. Please contact administrator.')
    
    elif user.user_type == 'teacher':
        try:
            profile = user.teacherprofile
            classes = Class.objects.filter(teacher=profile)
            total_students = sum(c.enrollment_set.count() for c in classes)
            
            # Recent assignments
            recent_assignments = Assignment.objects.filter(
                class_assigned__teacher=profile
            ).order_by('-created_at')[:5]
            
            context.update({
                'profile': profile,
                'classes': classes,
                'total_students': total_students,
                'recent_assignments': recent_assignments
            })
            
        except TeacherProfile.DoesNotExist:
            messages.warning(request, 'Teacher profile not found. Please contact administrator.')
    
    elif user.user_type == 'parent':
        try:
            profile = user.parentprofile
            connections = profile.parentstudentconnection_set.all()
            
            # Get children's recent performance
            children_data = []
            for connection in connections:
                student = connection.student
                recent_grades = Grade.objects.filter(student=student)[:5]
                avg_grade = recent_grades.aggregate(Avg('score'))['score__avg'] or 0
                
                children_data.append({
                    'student': student,
                    'avg_grade': round(avg_grade, 2),
                    'recent_grades': recent_grades
                })
            
            context.update({
                'profile': profile,
                'children_data': children_data
            })
            
        except ParentProfile.DoesNotExist:
            messages.warning(request, 'Parent profile not found. Please contact administrator.')
    
    return render(request, f'core/dashboard_{user.user_type}.html', context)
