from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, College, StudentProfile

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'role', 'is_active', 'date_joined']
    list_filter = ['role', 'is_active', 'date_joined']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Role', {'fields': ('role',)}),
    )
    
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Role', {'fields': ('role',)}),
    )


@admin.register(College)
class CollegeAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'location', 'established_year', 'is_active']
    list_filter = ['is_active', 'location']
    search_fields = ['name', 'code', 'location']
    ordering = ['name']


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['prn_number', 'full_name', 'college', 'branch', 'total_cgpa', 'status', 'created_at']
    list_filter = ['status', 'branch', 'college', 'all_papers_cleared']
    search_fields = ['prn_number', 'full_name', 'mobile']
    ordering = ['-created_at']
    
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'prn_number', 'full_name', 'college', 'branch', 'mobile', 'address')
        }),
        ('Academic Details', {
            'fields': ('sem1_sgpa', 'sem2_sgpa', 'sem3_sgpa', 'sem4_sgpa', 'sem5_sgpa', 'sem6_sgpa', 
                      'total_cgpa', 'all_papers_cleared')
        }),
        ('Documents', {
            'fields': ('resume',)
        }),
        ('Status', {
            'fields': ('status',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )