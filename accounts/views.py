from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from .forms import StudentRegistrationForm
from .models import User, StudentProfile, College
from placements.models import Company, StudentCompanyRegistration


def home(request):
    """Home page - redirects to dashboard based on role"""
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    return redirect('accounts:login')


def user_login(request):
    """Login view for all users"""
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('accounts:dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'accounts/login.html')


def user_logout(request):
    """Logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('accounts:login')


def student_register(request):
    """Student registration view"""
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registration successful! Your account is pending approval by the Placement Officer.')
            return redirect('accounts:login')
    else:
        form = StudentRegistrationForm()
    
    return render(request, 'accounts/student_register.html', {'form': form})


@login_required
def dashboard(request):
    """Dashboard view - redirects based on role"""
    user = request.user
    
    if user.role == 'admin':
        return admin_dashboard(request)
    elif user.role == 'placement_officer':
        return placement_officer_dashboard(request)
    elif user.role == 'student':
        return student_dashboard(request)
    else:
        messages.error(request, 'Invalid user role.')
        return redirect('accounts:login')


def admin_dashboard(request):
    """Admin Dashboard"""
    total_students = StudentProfile.objects.count()
    total_placed = StudentCompanyRegistration.objects.filter(status='placed').values('student').distinct().count()
    total_companies = Company.objects.count()
    total_colleges = College.objects.count()
    
    pending_students = StudentProfile.objects.filter(status='pending').count()
    active_companies = Company.objects.filter(is_active=True).count()
    
    context = {
        'total_students': total_students,
        'total_placed': total_placed,
        'total_companies': total_companies,
        'total_colleges': total_colleges,
        'pending_students': pending_students,
        'active_companies': active_companies,
    }
    return render(request, 'accounts/admin_dashboard.html', context)


def placement_officer_dashboard(request):
    """Placement Officer Dashboard"""
    total_students = StudentProfile.objects.filter(status='approved').count()
    pending_students = StudentProfile.objects.filter(status='pending').count()
    total_companies = Company.objects.count()
    total_registrations = StudentCompanyRegistration.objects.count()
    
    recent_students = StudentProfile.objects.filter(status='pending')[:10]
    recent_companies = Company.objects.all()[:5]
    
    context = {
        'total_students': total_students,
        'pending_students': pending_students,
        'total_companies': total_companies,
        'total_registrations': total_registrations,
        'recent_students': recent_students,
        'recent_companies': recent_companies,
    }
    return render(request, 'accounts/placement_officer_dashboard.html', context)


def student_dashboard(request):
    """Student Dashboard"""
    try:
        student_profile = request.user.student_profile
        
        # Check if student is approved
        if student_profile.status != 'approved':
            return render(request, 'accounts/student_pending.html', {'student': student_profile})
        
        # Get available companies for this student
        available_companies = Company.objects.filter(is_active=True)
        
        # Filter companies based on eligibility
        eligible_companies = []
        for company in available_companies:
            eligible_branches = [b.strip() for b in company.eligible_branches.split(',')]
            
            if (student_profile.branch in eligible_branches and 
                student_profile.total_cgpa >= company.minimum_cgpa and
                (not company.papers_cleared_required or student_profile.all_papers_cleared)):
                
                # Check if already registered
                is_registered = StudentCompanyRegistration.objects.filter(
                    student=student_profile, company=company
                ).exists()
                
                eligible_companies.append({
                    'company': company,
                    'is_registered': is_registered
                })
        
        # Get student's registrations
        my_registrations = StudentCompanyRegistration.objects.filter(student=student_profile)
        
        context = {
            'student': student_profile,
            'eligible_companies': eligible_companies,
            'my_registrations': my_registrations,
        }
        return render(request, 'accounts/student_dashboard.html', context)
        
    except StudentProfile.DoesNotExist:
        messages.error(request, 'Student profile not found.')
        return redirect('accounts:login')


@login_required
def approve_student(request, student_id):
    """Approve student registration - Placement Officer only"""
    if request.user.role != 'placement_officer':
        messages.error(request, 'Unauthorized access.')
        return redirect('accounts:dashboard')
    
    student = get_object_or_404(StudentProfile, id=student_id)
    student.status = 'approved'
    student.save()
    messages.success(request, f'Student {student.full_name} approved successfully.')
    return redirect('accounts:manage_students')


@login_required
def reject_student(request, student_id):
    """Reject student registration - Placement Officer only"""
    if request.user.role != 'placement_officer':
        messages.error(request, 'Unauthorized access.')
        return redirect('accounts:dashboard')
    
    student = get_object_or_404(StudentProfile, id=student_id)
    student.status = 'rejected'
    student.save()
    messages.warning(request, f'Student {student.full_name} rejected.')
    return redirect('accounts:manage_students')


@login_required
def manage_students(request):
    """Manage students - Placement Officer/Admin only"""
    if request.user.role not in ['placement_officer', 'admin']:
        messages.error(request, 'Unauthorized access.')
        return redirect('accounts:dashboard')
    
    # Filter options
    status_filter = request.GET.get('status', '')
    college_filter = request.GET.get('college', '')
    branch_filter = request.GET.get('branch', '')
    
    students = StudentProfile.objects.all()
    
    if status_filter:
        students = students.filter(status=status_filter)
    if college_filter:
        students = students.filter(college_id=college_filter)
    if branch_filter:
        students = students.filter(branch=branch_filter)
    
    colleges = College.objects.all()
    
    context = {
        'students': students,
        'colleges': colleges,
        'status_filter': status_filter,
        'college_filter': college_filter,
        'branch_filter': branch_filter,
    }
    return render(request, 'accounts/manage_students.html', context)