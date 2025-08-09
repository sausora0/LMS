from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password
from core.models import User, Department, Course, StudentProfile, TeacherProfile, ParentProfile

class Command(BaseCommand):
    help = 'Create sample data for CMU Smart Learning System'
    
    def handle(self, *args, **options):
        # Create departments
        cs_dept = Department.objects.create(
            name="Computer Science", 
            code="CS", 
            description="Computer Science Department"
        )
        
        # Create sample users
        # Student
        student_user = User.objects.create(
            username='student001',
            email='student@cmu.edu',
            first_name='Juan',
            last_name='Dela Cruz',
            user_type='student',
            password=make_password('password123')
        )
        
        StudentProfile.objects.create(
            user=student_user,
            student_id='2024-00001',
            department=cs_dept,
            year_level=2,
            gpa=3.5
        )
        
        # Teacher
        teacher_user = User.objects.create(
            username='teacher001',
            email='teacher@cmu.edu',
            first_name='Maria',
            last_name='Santos',
            user_type='teacher',
            password=make_password('password123')
        )
        
        TeacherProfile.objects.create(
            user=teacher_user,
            employee_id='EMP-001',
            department=cs_dept,
            specialization='Software Engineering'
        )
        
        # Parent
        parent_user = User.objects.create(
            username='parent001',
            email='parent@gmail.com',
            first_name='Roberto',
            last_name='Dela Cruz',
            user_type='parent',
            password=make_password('password123')
        )
        
        ParentProfile.objects.create(
            user=parent_user,
            occupation='Engineer'
        )
        
        self.stdout.write(
            self.style.SUCCESS('Successfully created sample data')
        )
