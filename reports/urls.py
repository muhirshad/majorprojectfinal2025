from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('generate/', views.generate_report, name='generate_report'),
    path('students/excel/', views.download_students_excel, name='download_students_excel'),
    path('students/pdf/', views.download_students_pdf, name='download_students_pdf'),
    path('company/<int:company_id>/excel/', views.download_company_registrations_excel, name='download_company_registrations_excel'),
    path('company/<int:company_id>/pdf/', views.download_company_registrations_pdf, name='download_company_registrations_pdf'),
    path('statistics/', views.placement_statistics, name='placement_statistics'),
]