from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from core.models import User, StudentProfile, TeacherProfile, ParentProfile, Department, Course
from academics.models import Class, Assignment, Grade, Attendance, Enrollment
from collaboration.models import Announcement, Message, ProgressReport

# Register models
admin.site.register(User, UserAdmin)
admin.site.register([
    StudentProfile, TeacherProfile, ParentProfile, Department, Course,
    Class, Assignment, Grade, Attendance, Enrollment,
    Announcement, Message, ProgressReport
])