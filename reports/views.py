from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from django.template.loader import get_template
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from weasyprint import HTML
import io
from accounts.models import StudentProfile, College
from placements.models import Company, StudentCompanyRegistration


@login_required
def generate_report(request):
    """Report generation page - Placement Officer/Admin only"""
    if request.user.role not in ['placement_officer', 'admin']:
        messages.error(request, 'Unauthorized access.')
        return redirect('accounts:dashboard')
    
    colleges = College.objects.all()
    companies = Company.objects.all()
    
    context = {
        'colleges': colleges,
        'companies': companies,
    }
    return render(request, 'reports/generate_report.html', context)


@login_required
def download_students_excel(request):
    """Download students data as Excel"""
    if request.user.role not in ['placement_officer', 'admin']:
        messages.error(request, 'Unauthorized access.')
        return redirect('accounts:dashboard')
    
    # Get filter parameters
    college_id = request.GET.get('college')
    branch = request.GET.get('branch')
    status = request.GET.get('status')
    
    # Filter students
    students = StudentProfile.objects.all()
    if college_id:
        students = students.filter(college_id=college_id)
    if branch:
        students = students.filter(branch=branch)
    if status:
        students = students.filter(status=status)
    
    # Create workbook
    wb = Workbook()
    ws = wb.active
    ws.title = "Students Report"
    
    # Header style
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")
    
    # Headers
    headers = ['PRN Number', 'Full Name', 'College', 'Branch', 'Mobile', 'CGPA', 
               'Papers Cleared', 'Status', 'Email']
    
    for col, header in enumerate(headers, start=1):
        cell = ws.cell(row=1, column=col)
        cell.value = header
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center')
    
    # Data rows
    for row, student in enumerate(students, start=2):
        ws.cell(row=row, column=1).value = student.prn_number
        ws.cell(row=row, column=2).value = student.full_name
        ws.cell(row=row, column=3).value = student.college.name
        ws.cell(row=row, column=4).value = student.get_branch_display()
        ws.cell(row=row, column=5).value = student.mobile
        ws.cell(row=row, column=6).value = float(student.total_cgpa)
        ws.cell(row=row, column=7).value = 'Yes' if student.all_papers_cleared else 'No'
        ws.cell(row=row, column=8).value = student.get_status_display()
        ws.cell(row=row, column=9).value = student.user.email
    
    # Adjust column widths
    for col in range(1, len(headers) + 1):
        ws.column_dimensions[chr(64 + col)].width = 20
    
    # Save to response
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=students_report.xlsx'
    wb.save(response)
    
    return response


@login_required
def download_students_pdf(request):
    """Download students data as PDF"""
    if request.user.role not in ['placement_officer', 'admin']:
        messages.error(request, 'Unauthorized access.')
        return redirect('accounts:dashboard')
    
    # Get filter parameters
    college_id = request.GET.get('college')
    branch = request.GET.get('branch')
    status = request.GET.get('status')
    
    # Filter students
    students = StudentProfile.objects.all()
    if college_id:
        students = students.filter(college_id=college_id)
    if branch:
        students = students.filter(branch=branch)
    if status:
        students = students.filter(status=status)
    
    # Render template
    template = get_template('reports/students_pdf.html')
    context = {'students': students}
    html_string = template.render(context)
    
    # Generate PDF
    pdf_file = HTML(string=html_string).write_pdf()
    
    # Return response
    response = HttpResponse(pdf_file, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename=students_report.pdf'
    
    return response


@login_required
def download_company_registrations_excel(request, company_id):
    """Download company registrations as Excel"""
    if request.user.role not in ['placement_officer', 'admin']:
        messages.error(request, 'Unauthorized access.')
        return redirect('accounts:dashboard')
    
    company = get_object_or_404(Company, id=company_id)
    registrations = StudentCompanyRegistration.objects.filter(company=company).select_related('student')
    
    # Create workbook
    wb = Workbook()
    ws = wb.active
    ws.title = "Registrations"
    
    # Header style
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")
    
    # Add company info
    ws['A1'] = f"Company: {company.company_name}"
    ws['A2'] = f"Job Title: {company.job_title}"
    ws['A3'] = f"Total Registrations: {registrations.count()}"
    
    # Headers
    headers = ['PRN Number', 'Name', 'College', 'Branch', 'CGPA', 'Mobile', 
               'Email', 'Status', 'Registered On']
    
    for col, header in enumerate(headers, start=1):
        cell = ws.cell(row=5, column=col)
        cell.value = header
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center')
    
    # Data rows
    for row, reg in enumerate(registrations, start=6):
        student = reg.student
        ws.cell(row=row, column=1).value = student.prn_number
        ws.cell(row=row, column=2).value = student.full_name
        ws.cell(row=row, column=3).value = student.college.name
        ws.cell(row=row, column=4).value = student.get_branch_display()
        ws.cell(row=row, column=5).value = float(student.total_cgpa)
        ws.cell(row=row, column=6).value = student.mobile
        ws.cell(row=row, column=7).value = student.user.email
        ws.cell(row=row, column=8).value = reg.get_status_display()
        ws.cell(row=row, column=9).value = reg.registered_at.strftime('%Y-%m-%d %H:%M')
    
    # Adjust column widths
    for col in range(1, len(headers) + 1):
        ws.column_dimensions[chr(64 + col)].width = 20
    
    # Save to response
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = f'attachment; filename={company.company_name}_registrations.xlsx'
    wb.save(response)
    
    return response


@login_required
def download_company_registrations_pdf(request, company_id):
    """Download company registrations as PDF"""
    if request.user.role not in ['placement_officer', 'admin']:
        messages.error(request, 'Unauthorized access.')
        return redirect('accounts:dashboard')
    
    company = get_object_or_404(Company, id=company_id)
    registrations = StudentCompanyRegistration.objects.filter(company=company).select_related('student')
    
    # Render template
    template = get_template('reports/company_registrations_pdf.html')
    context = {
        'company': company,
        'registrations': registrations
    }
    html_string = template.render(context)
    
    # Generate PDF
    pdf_file = HTML(string=html_string).write_pdf()
    
    # Return response
    response = HttpResponse(pdf_file, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename={company.company_name}_registrations.pdf'
    
    return response


@login_required
def placement_statistics(request):
    """Overall placement statistics - Admin/Placement Officer"""
    if request.user.role not in ['placement_officer', 'admin']:
        messages.error(request, 'Unauthorized access.')
        return redirect('accounts:dashboard')
    
    total_students = StudentProfile.objects.filter(status='approved').count()
    total_companies = Company.objects.count()
    total_registrations = StudentCompanyRegistration.objects.count()
    
    # Placed students (distinct)
    placed_students = StudentCompanyRegistration.objects.filter(status='placed').values('student').distinct().count()
    
    # Branch-wise statistics
    branch_stats = {}
    for choice in StudentProfile.BRANCH_CHOICES:
        branch_code = choice[0]
        branch_name = choice[1]
        branch_students = StudentProfile.objects.filter(branch=branch_code, status='approved').count()
        branch_placed = StudentCompanyRegistration.objects.filter(
            student__branch=branch_code, 
            status='placed'
        ).values('student').distinct().count()
        
        branch_stats[branch_name] = {
            'total': branch_students,
            'placed': branch_placed,
            'percentage': round((branch_placed / branch_students * 100) if branch_students > 0 else 0, 2)
        }
    
    # College-wise statistics
    college_stats = []
    for college in College.objects.all():
        college_students = StudentProfile.objects.filter(college=college, status='approved').count()
        college_placed = StudentCompanyRegistration.objects.filter(
            student__college=college,
            status='placed'
        ).values('student').distinct().count()
        
        college_stats.append({
            'name': college.name,
            'total': college_students,
            'placed': college_placed,
            'percentage': round((college_placed / college_students * 100) if college_students > 0 else 0, 2)
        })
    
    context = {
        'total_students': total_students,
        'total_companies': total_companies,
        'total_registrations': total_registrations,
        'placed_students': placed_students,
        'placement_percentage': round((placed_students / total_students * 100) if total_students > 0 else 0, 2),
        'branch_stats': branch_stats,
        'college_stats': college_stats,
    }
    
    return render(request, 'reports/placement_statistics.html', context)