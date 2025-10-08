#!/usr/bin/env python
"""
Script to populate initial data for the Polytechnic Placement Management System
Run this script after migrations: python populate_data.py
"""

import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'placement_portal.settings')
django.setup()

from accounts.models import User, College

def create_colleges():
    """Create 52+ polytechnic colleges in Kerala"""
    colleges_data = [
        {'name': 'Government Polytechnic College Thiruvananthapuram', 'code': 'GPTVM', 'location': 'Thiruvananthapuram, Kerala'},
        {'name': 'Government Polytechnic College Kollam', 'code': 'GPKOL', 'location': 'Kollam, Kerala'},
        {'name': 'Government Polytechnic College Pathanapuram', 'code': 'GPPAT', 'location': 'Pathanapuram, Kerala'},
        {'name': 'Government Polytechnic College Alappuzha', 'code': 'GPALP', 'location': 'Alappuzha, Kerala'},
        {'name': 'Government Polytechnic College Cherthala', 'code': 'GPCHE', 'location': 'Cherthala, Kerala'},
        {'name': 'Government Polytechnic College Kottayam', 'code': 'GPKOT', 'location': 'Kottayam, Kerala'},
        {'name': 'Government Polytechnic College Idukki', 'code': 'GPIDU', 'location': 'Idukki, Kerala'},
        {'name': 'Government Polytechnic College Ernakulam', 'code': 'GPEKM', 'location': 'Ernakulam, Kerala'},
        {'name': 'Government Polytechnic College Thrissur', 'code': 'GPTSR', 'location': 'Thrissur, Kerala'},
        {'name': 'Government Polytechnic College Palakkad', 'code': 'GPPAL', 'location': 'Palakkad, Kerala'},
        {'name': 'Government Polytechnic College Malappuram', 'code': 'GPMLP', 'location': 'Malappuram, Kerala'},
        {'name': 'Government Polytechnic College Kozhikode', 'code': 'GPKOZ', 'location': 'Kozhikode, Kerala'},
        {'name': 'Government Polytechnic College Wayanad', 'code': 'GPWAY', 'location': 'Wayanad, Kerala'},
        {'name': 'Government Polytechnic College Kannur', 'code': 'GPKAN', 'location': 'Kannur, Kerala'},
        {'name': 'Government Polytechnic College Kasaragod', 'code': 'GPKAS', 'location': 'Kasaragod, Kerala'},
        {'name': 'Government Polytechnic College Kalamassery', 'code': 'GPKLM', 'location': 'Kalamassery, Kerala'},
        {'name': 'Government Polytechnic College Perumbavoor', 'code': 'GPPER', 'location': 'Perumbavoor, Kerala'},
        {'name': 'Government Polytechnic College Attingal', 'code': 'GPATT', 'location': 'Attingal, Kerala'},
        {'name': 'Government Polytechnic College Nedumangad', 'code': 'GPNED', 'location': 'Nedumangad, Kerala'},
        {'name': 'Government Polytechnic College Balaramapuram', 'code': 'GPBAL', 'location': 'Balaramapuram, Kerala'},
        {'name': 'Government Polytechnic College Adoor', 'code': 'GPAD', 'location': 'Adoor, Kerala'},
        {'name': 'Government Polytechnic College Tiruvalla', 'code': 'GPTIR', 'location': 'Tiruvalla, Kerala'},
        {'name': 'Government Polytechnic College Changanassery', 'code': 'GPCHA', 'location': 'Changanassery, Kerala'},
        {'name': 'Government Polytechnic College Pala', 'code': 'GPPLA', 'location': 'Pala, Kerala'},
        {'name': 'Government Polytechnic College Muvattupuzha', 'code': 'GPMVT', 'location': 'Muvattupuzha, Kerala'},
        {'name': 'Government Polytechnic College Kothamangalam', 'code': 'GPKTH', 'location': 'Kothamangalam, Kerala'},
        {'name': 'Government Polytechnic College Thodupuzha', 'code': 'GPTHD', 'location': 'Thodupuzha, Kerala'},
        {'name': 'Government Polytechnic College Chalakudy', 'code': 'GPCHL', 'location': 'Chalakudy, Kerala'},
        {'name': 'Government Polytechnic College Kodungallur', 'code': 'GPKDG', 'location': 'Kodungallur, Kerala'},
        {'name': 'Government Polytechnic College Irinjalakuda', 'code': 'GPIRN', 'location': 'Irinjalakuda, Kerala'},
        {'name': 'Government Polytechnic College Guruvayur', 'code': 'GPGUR', 'location': 'Guruvayur, Kerala'},
        {'name': 'Government Polytechnic College Ottapalam', 'code': 'GPOTT', 'location': 'Ottapalam, Kerala'},
        {'name': 'Government Polytechnic College Shoranur', 'code': 'GPSHR', 'location': 'Shoranur, Kerala'},
        {'name': 'Government Polytechnic College Manjeri', 'code': 'GPMJR', 'location': 'Manjeri, Kerala'},
        {'name': 'Government Polytechnic College Tirur', 'code': 'GPTRU', 'location': 'Tirur, Kerala'},
        {'name': 'Government Polytechnic College Ponnani', 'code': 'GPPON', 'location': 'Ponnani, Kerala'},
        {'name': 'Government Polytechnic College Vadakara', 'code': 'GPVAD', 'location': 'Vadakara, Kerala'},
        {'name': 'Government Polytechnic College Koyilandy', 'code': 'GPKOY', 'location': 'Koyilandy, Kerala'},
        {'name': 'Government Polytechnic College Thalassery', 'code': 'GPTHL', 'location': 'Thalassery, Kerala'},
        {'name': 'Government Polytechnic College Payyanur', 'code': 'GPPAY', 'location': 'Payyanur, Kerala'},
        {'name': 'Government Polytechnic College Kanhangad', 'code': 'GPKNH', 'location': 'Kanhangad, Kerala'},
        {'name': 'TKM College of Engineering Polytechnic Kollam', 'code': 'TKMKOL', 'location': 'Kollam, Kerala'},
        {'name': 'Sree Narayana Polytechnic Kollam', 'code': 'SNPKOL', 'location': 'Kollam, Kerala'},
        {'name': 'Carmel Polytechnic Alappuzha', 'code': 'CARPAL', 'location': 'Alappuzha, Kerala'},
        {'name': 'St. Josephs Polytechnic Kottayam', 'code': 'SJPKOT', 'location': 'Kottayam, Kerala'},
        {'name': 'Marian Polytechnic Kottayam', 'code': 'MARPKOT', 'location': 'Kottayam, Kerala'},
        {'name': 'Rajagiri Polytechnic Kakkanad', 'code': 'RAJKAK', 'location': 'Kakkanad, Kerala'},
        {'name': 'LBS Polytechnic Thrissur', 'code': 'LBSTSR', 'location': 'Thrissur, Kerala'},
        {'name': 'NSS Polytechnic Pandalam', 'code': 'NSSPAN', 'location': 'Pandalam, Kerala'},
        {'name': 'Model Polytechnic Kalamassery', 'code': 'MODKLM', 'location': 'Kalamassery, Kerala'},
        {'name': 'AWH Polytechnic Calicut', 'code': 'AWHCLC', 'location': 'Calicut, Kerala'},
        {'name': 'MES Polytechnic Malappuram', 'code': 'MESMLP', 'location': 'Malappuram, Kerala'},
        {'name': 'IHRD Polytechnic Kannur', 'code': 'IHRDKAN', 'location': 'Kannur, Kerala'},
    ]
    
    created_count = 0
    for college_data in colleges_data:
        college, created = College.objects.get_or_create(
            code=college_data['code'],
            defaults={
                'name': college_data['name'],
                'location': college_data['location'],
                'is_active': True
            }
        )
        if created:
            created_count += 1
            print(f"✓ Created: {college.name}")
    
    print(f"\n{created_count} colleges created successfully!")


def create_admin_user():
    """Create admin user"""
    if not User.objects.filter(username='admin').exists():
        admin = User.objects.create_superuser(
            username='admin',
            email='admin@polytechnic.edu',
            password='admin123',
            role='admin'
        )
        print(f"✓ Admin user created: username='admin', password='admin123'")
    else:
        print("Admin user already exists")


def create_placement_officer():
    """Create placement officer user"""
    if not User.objects.filter(username='placement_officer').exists():
        officer = User.objects.create_user(
            username='placement_officer',
            email='officer@polytechnic.edu',
            password='officer123',
            role='placement_officer',
            is_staff=True
        )
        print(f"✓ Placement Officer created: username='placement_officer', password='officer123'")
    else:
        print("Placement Officer already exists")


def main():
    print("=" * 60)
    print("KERALA POLYTECHNIC PLACEMENT MANAGEMENT SYSTEM - DATA SETUP")
    print("=" * 60)
    print("\n1. Creating Colleges...")
    create_colleges()
    
    print("\n2. Creating Admin User...")
    create_admin_user()
    
    print("\n3. Creating Placement Officer...")
    create_placement_officer()
    
    print("\n" + "=" * 60)
    print("DATA SETUP COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    print("\nYou can now login with:")
    print("  Admin: username='admin', password='admin123'")
    print("  Placement Officer: username='placement_officer', password='officer123'")
    print("\nRun: python3 manage.py runserver")
    print("Visit: http://127.0.0.1:8000/")


if __name__ == '__main__':
    main()
