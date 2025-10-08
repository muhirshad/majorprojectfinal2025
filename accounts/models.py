from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    """Custom User Model with Roles"""
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('placement_officer', 'Placement Officer'),
        ('student', 'Student'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    
    def __str__(self):
        return f"{self.username} - {self.get_role_display()}"


class College(models.Model):
    """College Model for 52+ Polytechnic Colleges"""
    name = models.CharField(max_length=200, unique=True)
    code = models.CharField(max_length=20, unique=True)
    location = models.CharField(max_length=200)
    established_year = models.IntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class StudentProfile(models.Model):
    """Student Profile with Academic Details"""
    BRANCH_CHOICES = (
        ('computer', 'Computer Engineering'),
        ('mechanical', 'Mechanical Engineering'),
        ('civil', 'Civil Engineering'),
        ('electrical', 'Electrical Engineering'),
        ('electronics', 'Electronics Engineering'),
        ('it', 'Information Technology'),
        ('automobile', 'Automobile Engineering'),
        ('chemical', 'Chemical Engineering'),
    )
    
    STATUS_CHOICES = (
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    prn_number = models.CharField(max_length=50, unique=True, verbose_name='PRN Number')
    full_name = models.CharField(max_length=200)
    college = models.ForeignKey(College, on_delete=models.CASCADE, related_name='students')
    branch = models.CharField(max_length=50, choices=BRANCH_CHOICES)
    address = models.TextField()
    mobile = models.CharField(max_length=15)
    
    # Academic Details
    sem1_sgpa = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    sem2_sgpa = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    sem3_sgpa = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    sem4_sgpa = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    sem5_sgpa = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    sem6_sgpa = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    
    total_cgpa = models.DecimalField(max_digits=4, decimal_places=2)
    all_papers_cleared = models.BooleanField(default=False)
    
    # Resume
    resume = models.FileField(upload_to='resumes/', null=True, blank=True)
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.prn_number} - {self.full_name}"