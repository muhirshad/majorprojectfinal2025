from django.contrib import admin
from .models import Company, StudentCompanyRegistration

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'job_title', 'minimum_cgpa', 'registration_deadline', 
                   'is_active', 'get_registered_students_count']
    list_filter = ['is_active', 'registration_deadline', 'minimum_cgpa']
    search_fields = ['company_name', 'job_title', 'job_location']
    ordering = ['-created_at']
    
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Company Details', {
            'fields': ('company_name', 'job_title', 'job_description', 'package_offered', 'job_location')
        }),
        ('Eligibility Criteria', {
            'fields': ('eligible_branches', 'minimum_cgpa', 'papers_cleared_required')
        }),
        ('Important Dates', {
            'fields': ('registration_deadline', 'interview_date')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(StudentCompanyRegistration)
class StudentCompanyRegistrationAdmin(admin.ModelAdmin):
    list_display = ['student', 'company', 'status', 'registered_at']
    list_filter = ['status', 'registered_at', 'company']
    search_fields = ['student__prn_number', 'student__full_name', 'company__company_name']
    ordering = ['-registered_at']
    
    readonly_fields = ['registered_at', 'updated_at']
    
    fieldsets = (
        ('Registration Details', {
            'fields': ('student', 'company', 'status')
        }),
        ('Notes', {
            'fields': ('notes',)
        }),
        ('Timestamps', {
            'fields': ('registered_at', 'updated_at')
        }),
    )