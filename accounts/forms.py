from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, StudentProfile, College

class StudentRegistrationForm(UserCreationForm):
    """Form for Student Registration"""
    
    # Basic Details
    username = forms.CharField(max_length=150, widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control'}))
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    password2 = forms.CharField(label='Confirm Password', widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    
    # Student Profile Details
    prn_number = forms.CharField(
        max_length=50,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter PRN Number'})
    )
    full_name = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Full Name'})
    )
    college = forms.ModelChoiceField(
        queryset=College.objects.filter(is_active=True),
        widget=forms.Select(attrs={'class': 'form-control'}),
        empty_label="Select College"
    )
    branch = forms.ChoiceField(
        choices=StudentProfile.BRANCH_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    mobile = forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '10-digit mobile number'})
    )
    address = forms.CharField(
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter Address'})
    )
    
    # Academic Details
    sem1_sgpa = forms.DecimalField(
        max_digits=4, decimal_places=2, required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'max': '10'})
    )
    sem2_sgpa = forms.DecimalField(
        max_digits=4, decimal_places=2, required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'max': '10'})
    )
    sem3_sgpa = forms.DecimalField(
        max_digits=4, decimal_places=2, required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'max': '10'})
    )
    sem4_sgpa = forms.DecimalField(
        max_digits=4, decimal_places=2, required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'max': '10'})
    )
    sem5_sgpa = forms.DecimalField(
        max_digits=4, decimal_places=2, required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'max': '10'})
    )
    sem6_sgpa = forms.DecimalField(
        max_digits=4, decimal_places=2, required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'max': '10'})
    )
    
    total_cgpa = forms.DecimalField(
        max_digits=4, decimal_places=2,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0', 'max': '10'})
    )
    
    all_papers_cleared = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    
    resume = forms.FileField(
        required=False,
        widget=forms.FileInput(attrs={'class': 'form-control'})
    )
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'student'
        if commit:
            user.save()
            # Create Student Profile
            StudentProfile.objects.create(
                user=user,
                prn_number=self.cleaned_data['prn_number'],
                full_name=self.cleaned_data['full_name'],
                college=self.cleaned_data['college'],
                branch=self.cleaned_data['branch'],
                mobile=self.cleaned_data['mobile'],
                address=self.cleaned_data['address'],
                sem1_sgpa=self.cleaned_data.get('sem1_sgpa'),
                sem2_sgpa=self.cleaned_data.get('sem2_sgpa'),
                sem3_sgpa=self.cleaned_data.get('sem3_sgpa'),
                sem4_sgpa=self.cleaned_data.get('sem4_sgpa'),
                sem5_sgpa=self.cleaned_data.get('sem5_sgpa'),
                sem6_sgpa=self.cleaned_data.get('sem6_sgpa'),
                total_cgpa=self.cleaned_data['total_cgpa'],
                all_papers_cleared=self.cleaned_data['all_papers_cleared'],
                resume=self.cleaned_data.get('resume'),
                status='pending'
            )
        return user