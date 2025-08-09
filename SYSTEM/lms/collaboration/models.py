from django.db import models
from core.models import User, StudentProfile, TeacherProfile, ParentProfile
from academics.models import Class

class Announcement(models.Model):
    AUDIENCE_CHOICES = (
        ('all', 'All Users'),
        ('students', 'Students Only'),
        ('teachers', 'Teachers Only'),
        ('parents', 'Parents Only'),
        ('class', 'Specific Class'),
    )
    
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    audience = models.CharField(max_length=10, choices=AUDIENCE_CHOICES)
    target_class = models.ForeignKey(Class, on_delete=models.CASCADE, null=True, blank=True)
    is_urgent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']

class Message(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
    subject = models.CharField(max_length=200)
    content = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    parent_message = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']

class ParentStudentConnection(models.Model):
    parent = models.ForeignKey(ParentProfile, on_delete=models.CASCADE)
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    relationship = models.CharField(max_length=50, choices=(
        ('mother', 'Mother'),
        ('father', 'Father'),
        ('guardian', 'Guardian'),
        ('other', 'Other'),
    ))
    is_primary = models.BooleanField(default=False)
    
    class Meta:
        unique_together = ('parent', 'student')

class ProgressReport(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    generated_by = models.ForeignKey(User, on_delete=models.CASCADE)
    report_period = models.CharField(max_length=50)  # e.g., "Midterm", "Final", "Monthly"
    overall_grade = models.DecimalField(max_digits=4, decimal_places=2)
    attendance_rate = models.DecimalField(max_digits=5, decimal_places=2)
    behavioral_notes = models.TextField(blank=True)
    academic_notes = models.TextField(blank=True)
    recommendations = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']