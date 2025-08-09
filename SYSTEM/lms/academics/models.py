from django.db import models
from core.models import User, Course, StudentProfile, TeacherProfile

class Class(models.Model):
    SEMESTER_CHOICES = (
        ('1', 'First Semester'),
        ('2', 'Second Semester'),
        ('summer', 'Summer'),
    )
    
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    teacher = models.ForeignKey(TeacherProfile, on_delete=models.CASCADE)
    semester = models.CharField(max_length=10, choices=SEMESTER_CHOICES)
    academic_year = models.CharField(max_length=9)  # e.g., "2024-2025"
    section = models.CharField(max_length=10)
    schedule = models.CharField(max_length=100)
    room = models.CharField(max_length=20)
    max_students = models.PositiveIntegerField(default=30)
    
    class Meta:
        verbose_name_plural = "Classes"
    
    def __str__(self):
        return f"{self.course.code} - {self.section} ({self.academic_year})"

class Enrollment(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    class_enrolled = models.ForeignKey(Class, on_delete=models.CASCADE)
    date_enrolled = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=(
        ('active', 'Active'),
        ('dropped', 'Dropped'),
        ('completed', 'Completed'),
    ), default='active')
    
    class Meta:
        unique_together = ('student', 'class_enrolled')

class Assignment(models.Model):
    ASSIGNMENT_TYPES = (
        ('homework', 'Homework'),
        ('quiz', 'Quiz'),
        ('exam', 'Exam'),
        ('project', 'Project'),
        ('activity', 'Activity'),
    )
    
    class_assigned = models.ForeignKey(Class, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    assignment_type = models.CharField(max_length=20, choices=ASSIGNMENT_TYPES)
    due_date = models.DateTimeField()
    max_score = models.DecimalField(max_digits=6, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.class_assigned.course.code} - {self.title}"

class Grade(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE)
    score = models.DecimalField(max_digits=6, decimal_places=2)
    feedback = models.TextField(blank=True)
    graded_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('student', 'assignment')
    
    def percentage(self):
        return (self.score / self.assignment.max_score) * 100

class Attendance(models.Model):
    STATUS_CHOICES = (
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('late', 'Late'),
        ('excused', 'Excused'),
    )
    
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    class_attended = models.ForeignKey(Class, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    notes = models.TextField(blank=True)
    recorded_by = models.ForeignKey(User, on_delete=models.CASCADE)
    
    class Meta:
        unique_together = ('student', 'class_attended', 'date')
