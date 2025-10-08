<<<<<<< HEAD
# Kerala Polytechnic Placement Management System

A comprehensive Django web application for managing placement activities across 53+ polytechnic colleges in Kerala with a single Placement Officer managing all operations.

## 🎯 Features

### User Roles

#### 1. **Admin (Central Authority)**
- Manage all college details
- Manage Placement Officer account
- View comprehensive statistics
- Generate and download placement reports (Excel/PDF)

#### 2. **Placement Officer (Single Officer for All Colleges)**
- Approve and verify student registrations
- Add and manage company/placement details
- View students by college, branch, and placement status
- Update student registration status
- Generate custom filtered reports (PDF/Excel)

#### 3. **Student**
- Register with complete academic details
- Select college from 53+ Kerala polytechnic colleges
- View available placement opportunities
- Register for companies
- Track placement status

### Core Functionalities

✅ **Multi-College Support** - Manages 53+ polytechnic colleges in Kerala  
✅ **Student Registration** - Complete profile with academic details  
✅ **Company Management** - Add companies with eligibility criteria  
✅ **Automatic Eligibility Checking** - Based on CGPA, branch, and papers cleared  
✅ **Status Tracking** - Applied, Shortlisted, Selected, Rejected, Placed  
✅ **Report Generation** - PDF and Excel reports with filtering  
✅ **Placement Statistics** - College-wise and branch-wise analytics  

## 🛠️ Technology Stack

- **Backend**: Django 5.2.7 (Python)
- **Frontend**: HTML, CSS, Bootstrap 5.3
- **Database**: SQLite (can be changed to MySQL/PostgreSQL)
- **PDF Generation**: WeasyPrint
- **Excel Generation**: openpyxl

## 📋 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Navigate to Project
```bash
cd /home/claude/placement_system

pip3 install -r requirements.txt

python3 manage.py migrate

python3 populate_data.py

python3 manage.py runserver

placement_system/
├── accounts/               # User authentication and student profiles
│   ├── models.py          # User, College, StudentProfile models
│   ├── views.py           # Login, registration, dashboards
│   ├── forms.py           # Student registration form
│   └── admin.py           # Admin interface
├── placements/            # Company and registration management
│   ├── models.py          # Company, StudentCompanyRegistration
│   ├── views.py           # Company CRUD, student registration
│   ├── forms.py           # Company and status update forms
│   └── admin.py           # Admin interface
├── reports/               # Report generation
│   ├── views.py           # PDF/Excel generation, statistics
│   └── templates/         # PDF templates
├── templates/             # HTML templates
│   ├── base.html         # Base template with Bootstrap
│   ├── accounts/         # Account-related templates
│   ├── placements/       # Placement-related templates
│   └── reports/          # Report templates
├── placement_portal/      # Project settings
│   ├── settings.py       # Django settings
│   └── urls.py           # URL routing
├── manage.py             # Django management script
├── populate_data.py      # Initial data population script
└── db.sqlite3           # SQLite database

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',  # or postgresql
        'NAME': 'your_database_name',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',  # or 5432 for PostgreSQL
    }
}

BRANCH_CHOICES = (
    # ... existing choices ...
    ('new_branch', 'New Branch Name'),
)

python3 populate_data.py
pip3 install -r requirements.txt
rm db.sqlite3
python3 manage.py migrate
python3 populate_data.py
python3 manage.py collectstatic
python3 manage.py test
python3 manage.py createsuperuser
python3 manage.py makemigrations
python3 manage.py migrate
=======
# majorprojectfinal2025
>>>>>>> f5cf4b782da70e6383c158b0bd0d152bc7292757
