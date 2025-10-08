from django import forms
from .models import Company, StudentCompanyRegistration

class CompanyForm(forms.ModelForm):
    """Form for Adding/Editing Company Details"""
    
    class Meta:
        model = Company
        fields = [
            'company_name', 'job_title', 'job_description',
            'eligible_branches', 'minimum_cgpa', 'papers_cleared_required',
            'package_offered', 'job_location',
            'registration_deadline', 'interview_date', 'is_active'
        ]
        widgets = {
            'company_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Company Name'}),
            'job_title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Software Engineer'}),
            'job_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 
                                                     'placeholder': 'Job description from company email'}),
            'eligible_branches': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'e.g., computer,it,electronics (comma-separated)'
            }),
            'minimum_cgpa': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'max': '10'}),
            'papers_cleared_required': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'package_offered': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 3.5 LPA'}),
            'job_location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Mumbai, Pune'}),
            'registration_deadline': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'interview_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'eligible_branches': 'Eligible Branches (comma-separated codes)',
            'minimum_cgpa': 'Minimum CGPA Required',
            'papers_cleared_required': 'All Papers Must Be Cleared',
        }


class UpdateRegistrationStatusForm(forms.ModelForm):
    """Form for Placement Officer to Update Student Registration Status"""
    
    class Meta:
        model = StudentCompanyRegistration
        fields = ['status', 'notes']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 
                                          'placeholder': 'Add notes about this registration'}),
        }