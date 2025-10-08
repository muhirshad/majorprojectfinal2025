from django.urls import path
from . import views

app_name = 'placements'

urlpatterns = [
    path('companies/', views.company_list, name='company_list'),
    path('companies/add/', views.add_company, name='add_company'),
    path('companies/<int:company_id>/', views.company_detail, name='company_detail'),
    path('companies/<int:company_id>/edit/', views.edit_company, name='edit_company'),
    path('companies/<int:company_id>/delete/', views.delete_company, name='delete_company'),
    path('companies/<int:company_id>/register/', views.register_for_company, name='register_for_company'),
    path('my-registrations/', views.my_registrations, name='my_registrations'),
    path('registration/<int:registration_id>/update-status/', views.update_registration_status, name='update_registration_status'),
]