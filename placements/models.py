from django.db import models
from accounts.models import StudentProfile

class Company(models.Model):
    """Company/Placement Details"""
    company_name = models.CharField(max_length=200)
    job_title = models.CharField(max_length=200)
    job_description = models.TextField()
    
    # Eligibility Criteria
    eligible_branches = models.CharField(max_length=500, help_text="Comma-separated branch codes")
    minimum_cgpa = models.DecimalField(max_digits=4, decimal_places=2)
    papers_cleared_required = models.BooleanField(default=True)
    
    # Package Details
    package_offered = models.CharField(max_length=100, blank=True)
    job_location = models.CharField(max_length=200, blank=True)
    
    # Important Dates
    registration_deadline = models.DateField()
    interview_date = models.DateField(null=True, blank=True)
    
    # Status
    is_active = models.BooleanField(default=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Companies'
    
    def __str__(self):
        return f"{self.company_name} - {self.job_title}"
    
    def get_registered_students_count(self):
        return self.registrations.count()


class StudentCompanyRegistration(models.Model):
    """Student Registration for Company Placements"""
    STATUS_CHOICES = (
        ('applied', 'Applied'),
        ('shortlisted', 'Shortlisted'),
        ('selected', 'Selected'),
        ('rejected', 'Rejected'),
        ('placed', 'Placed'),
    )
    
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='company_registrations')
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='registrations')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='applied')
    
    # Timestamps
    registered_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Notes from placement officer
    notes = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-registered_at']
        unique_together = ['student', 'company']
    
    def __str__(self):
        return f"{self.student.prn_number} - {self.company.company_name}"