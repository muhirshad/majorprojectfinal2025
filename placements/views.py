from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Company, StudentCompanyRegistration
from .forms import CompanyForm, UpdateRegistrationStatusForm
from accounts.models import StudentProfile


@login_required
def company_list(request):
    """List all companies - Placement Officer/Admin"""
    if request.user.role not in ['placement_officer', 'admin']:
        messages.error(request, 'Unauthorized access.')
        return redirect('accounts:dashboard')
    
    companies = Company.objects.all()
    return render(request, 'placements/company_list.html', {'companies': companies})


@login_required
def add_company(request):
    """Add new company - Placement Officer only"""
    if request.user.role != 'placement_officer':
        messages.error(request, 'Unauthorized access.')
        return redirect('accounts:dashboard')
    
    if request.method == 'POST':
        form = CompanyForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Company added successfully!')
            return redirect('placements:company_list')
    else:
        form = CompanyForm()
    
    return render(request, 'placements/add_company.html', {'form': form})


@login_required
def edit_company(request, company_id):
    """Edit company - Placement Officer only"""
    if request.user.role != 'placement_officer':
        messages.error(request, 'Unauthorized access.')
        return redirect('accounts:dashboard')
    
    company = get_object_or_404(Company, id=company_id)
    
    if request.method == 'POST':
        form = CompanyForm(request.POST, instance=company)
        if form.is_valid():
            form.save()
            messages.success(request, 'Company updated successfully!')
            return redirect('placements:company_list')
    else:
        form = CompanyForm(instance=company)
    
    return render(request, 'placements/edit_company.html', {'form': form, 'company': company})


@login_required
def delete_company(request, company_id):
    """Delete company - Placement Officer only"""
    if request.user.role != 'placement_officer':
        messages.error(request, 'Unauthorized access.')
        return redirect('accounts:dashboard')
    
    company = get_object_or_404(Company, id=company_id)
    company.delete()
    messages.success(request, 'Company deleted successfully!')
    return redirect('placements:company_list')


@login_required
def company_detail(request, company_id):
    """View company details and registered students"""
    company = get_object_or_404(Company, id=company_id)
    
    # Get all registered students for this company
    registrations = StudentCompanyRegistration.objects.filter(company=company).select_related('student')
    
    context = {
        'company': company,
        'registrations': registrations,
    }
    return render(request, 'placements/company_detail.html', context)


@login_required
def register_for_company(request, company_id):
    """Student registers for a company"""
    if request.user.role != 'student':
        messages.error(request, 'Only students can register for companies.')
        return redirect('accounts:dashboard')
    
    try:
        student_profile = request.user.student_profile
        
        if student_profile.status != 'approved':
            messages.error(request, 'Your profile must be approved before registering for companies.')
            return redirect('accounts:dashboard')
        
        company = get_object_or_404(Company, id=company_id)
        
        # Check if already registered
        if StudentCompanyRegistration.objects.filter(student=student_profile, company=company).exists():
            messages.warning(request, 'You have already registered for this company.')
            return redirect('accounts:dashboard')
        
        # Check eligibility
        eligible_branches = [b.strip() for b in company.eligible_branches.split(',')]
        
        if student_profile.branch not in eligible_branches:
            messages.error(request, 'You are not eligible for this company (branch requirement).')
            return redirect('accounts:dashboard')
        
        if student_profile.total_cgpa < company.minimum_cgpa:
            messages.error(request, 'You are not eligible for this company (CGPA requirement).')
            return redirect('accounts:dashboard')
        
        if company.papers_cleared_required and not student_profile.all_papers_cleared:
            messages.error(request, 'You are not eligible for this company (papers must be cleared).')
            return redirect('accounts:dashboard')
        
        # Check if deadline has passed
        if company.registration_deadline < timezone.now().date():
            messages.error(request, 'Registration deadline has passed.')
            return redirect('accounts:dashboard')
        
        # Create registration
        StudentCompanyRegistration.objects.create(
            student=student_profile,
            company=company,
            status='applied'
        )
        
        messages.success(request, f'Successfully registered for {company.company_name}!')
        return redirect('accounts:dashboard')
        
    except StudentProfile.DoesNotExist:
        messages.error(request, 'Student profile not found.')
        return redirect('accounts:dashboard')


@login_required
def update_registration_status(request, registration_id):
    """Update student registration status - Placement Officer only"""
    if request.user.role != 'placement_officer':
        messages.error(request, 'Unauthorized access.')
        return redirect('accounts:dashboard')
    
    registration = get_object_or_404(StudentCompanyRegistration, id=registration_id)
    
    if request.method == 'POST':
        form = UpdateRegistrationStatusForm(request.POST, instance=registration)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration status updated successfully!')
            return redirect('placements:company_detail', company_id=registration.company.id)
    else:
        form = UpdateRegistrationStatusForm(instance=registration)
    
    context = {
        'form': form,
        'registration': registration,
    }
    return render(request, 'placements/update_registration_status.html', context)


@login_required
def my_registrations(request):
    """Student's registrations"""
    if request.user.role != 'student':
        messages.error(request, 'Unauthorized access.')
        return redirect('accounts:dashboard')
    
    try:
        student_profile = request.user.student_profile
        registrations = StudentCompanyRegistration.objects.filter(student=student_profile)
        
        context = {
            'registrations': registrations,
        }
        return render(request, 'placements/my_registrations.html', context)
        
    except StudentProfile.DoesNotExist:
        messages.error(request, 'Student profile not found.')
        return redirect('accounts:dashboard')