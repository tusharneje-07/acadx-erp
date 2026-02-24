# ACADX - Enterprise Resource Planning (ERP) System

## Overview

**ACADX** is a powerful, intuitive Enterprise Resource Planning (ERP) system designed specifically for **Schools, Colleges, and Polytechnic Institutions**. The system streamlines academic operations, reduces administrative stress, and enhances collaboration among faculty, students, and administrative staff.

### Tagline
*"Seamless access to your enterprise's potential."*

### Why ACADX?

ACADX is a comprehensive academic management system that:
- **Securely stores academic data** including manual and micro project marks
- **Facilitates easy access** for students and teachers
- **Streamlines exam processes** by managing NOD and Hall Ticket issuance
- **Reduces administrative stress** through automation
- **Supports seamless information sharing** among faculty
- **Enhances collaboration and efficiency** across departments
- **Leverages technology** to improve college operations
- **Promotes transparency** in academic processes

### Platform Availability

ACADX is designed for both:
- **📱 Mobile**: Full-featured mobile responsive interface
- **🖥️ Desktop**: Complete desktop web application

### Target Users

The system is tailored for diverse user groups:
- **HODs (Heads of Department)**: Department-level oversight and management
- **Faculty**: Subject teachers for attendance and grading
- **Lab Assistants**: Practical session and equipment management
- **Students**: Self-service portal for academic records

### Contact & Support
For more information contact us at: **help.acadx@gmail.com**

## About Enterprise Resource Planning (ERP)

Enterprise resource planning (ERP) system enables an organization to integrate all its primary business processes in order to enhance efficiency and maintain a competitive position. Successful implementation of ERP system enables an organization to realize benefits in terms of improved productivity and competitive advantage.

### Implementation Insights

Literature suggests that though ERP systems have been implemented all over the world by many companies, understanding and implementing ERP is a challenging task as there is high cost and risk involved. Since ERP implementation affects entire organization such as process, people, and culture, there are a number of challenges that companies may encounter in implementing ERP systems.

**ACADX** addresses these challenges by:
- Providing an intuitive, user-friendly interface
- Offering modular implementation for phased deployment
- Minimizing training requirements with familiar workflows
- Reducing costs through efficient automation
- Ensuring smooth integration with existing processes

## Key Features

### 1. Student Attendance Management System (SAMS)

**SAMS** offers a wide array of features for comprehensive attendance management:

#### Core Features:
- **Interactive Dashboard**: Real-time visualization of attendance data with graphical representations
- **Low Attendance Alerts**: Automatic notifications for students falling below attendance thresholds
- **Attendance Sheets**: Generate detailed attendance sheets for record-keeping
- **Subject-wise Attendance Tracking**: Monitor attendance for each subject separately with percentage calculations
- **Day-wise Attendance Records**: Maintain detailed daily attendance logs with date-specific tracking
- **AI-powered Generative Report**: Automated report generation with insights and analytics

#### Operations:
- **Date Adjustment**: Flexible date management for attendance records
- **Calculation Parameters**: Customizable parameters for attendance percentage calculations
- **PDF/Excel File Exports**: Export attendance reports in multiple formats for all registered classes
- **Mobile & Desktop Support**: Fully responsive design works seamlessly on both platforms
- **WhatsApp Integration**: Instantly share attendance reports through WhatsApp

Users can efficiently access, manage, and monitor student attendance in a seamless manner with real-time statistics and comprehensive reporting tools.

### 2. Academic Score Management (SASM)

**SASM** simplifies the management of student academic scores with powerful features:

#### Core Features:
- **Grade Tracking**: Real-time tracking of student grades across all subjects
- **Subject Registration**: Easy registration and management of subjects
- **Subject Deletion**: Remove obsolete subjects from the system
- **Score Entry & Management**: Intuitive interface for entering and updating student marks

#### Advanced Capabilities:
- **Effortless Record Maintenance**: Easy to maintain and access academic records
- **PDF and Excel Exports**: Generate reports in multiple formats
- **MSBTE Marking Format Compatibility**: Fully compatible with MSBTE marking formats including:
  - **D5 Format**: Standard marking format
  - **K3 Format**: Practical/Lab assessment format
  - **Other MSBTE Formats**: Support for various examination schemes

#### Display Features:
- **Student Information Panel**: Complete student details including enrollment number, name, class, division, and subject information
- **Practical Marks Entry**: Dedicated interface for entering practical/lab marks
- **Course Information**: Display of subject code, semester, and course details
- **Mark Distribution**: Support for multiple practicals and assessments

### 3. Digital No Objection Certificate (DNOC)

**DNOC** streamlines the process of tracking and managing student academic submissions and clearances:

#### Multi-level Processing:
- **Faculty Level**: Initial review and approval by subject teachers
- **HOD Level**: Department head verification and approval
- **Lab Assistants**: Practical and equipment clearance verification

#### Key Features:
- **Paperless Processing**: Complete digital workflow eliminating physical paperwork
- **No Objection Certificates**: Automated generation of NOC for students who have met all academic requirements
- **Progress Tracking**: Real-time tracking of clearance status at each level
- **Student Submissions**: Track academic submissions including:
  - Subject-wise clearances
  - Department approvals
  - Lab equipment returns
  - Library clearances

#### Benefits:
- **Eliminates Delays**: Streamlined process reduces processing time
- **Minimizes Administrative Overhead**: Automated workflow reduces manual intervention
- **Efficient Tracking**: Complete visibility of clearance status
- **Digital Records**: Secure storage of all clearance records

### 4. Mark Attendance Module

A dedicated mobile-optimized module for quick attendance marking:

#### Features:
- **Effortless Subject Selection**: Select subjects and classes based on faculty schedule
- **Roll Number Selection**: Mark attendance by simply selecting absent students' roll numbers
- **Visual Calendar Interface**: Month view with color-coded attendance status (present/absent)
- **WhatsApp Share Option**: Instantly share attendance reports for specific lectures or practicals via WhatsApp
- **Attendance Type Selection**: Choose between Theory and Practical attendance
- **Division & Batch Management**: Support for multiple divisions and batches
- **Subject Code Entry**: Quick subject selection using subject codes
- **Real-time Sync**: Immediate update of attendance data across all modules

#### User Experience:
- **Mobile-First Design**: Optimized for smartphones and tablets
- **Quick Access**: Fast attendance marking with minimal steps
- **Batch Operations**: Mark attendance for entire classes efficiently
- **Enhanced Communication**: Direct sharing capabilities improve faculty-student communication

### 5. Dynamic Data Fetch Management (DDFM)
- **Real-time Data Access**: Fetch and manage academic data dynamically
- **Data Integration**: Seamless integration between different modules
- **Centralized Data Management**: Single source of truth for all academic data

## Technology Stack

### Backend
- **Framework**: Python Django 5.0
- **Database**: MySQL (MariaDB 10.4.28)
- **ORM**: Django ORM for database operations
- **Authentication**: Django built-in authentication system

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with Bootstrap
- **JavaScript**: Interactive user interfaces
- **Bootstrap**: Responsive design framework

### Additional Technologies
- **ReportLab**: PDF generation for reports
- **Pandas & NumPy**: Data analysis and processing
- **XlsxWriter**: Excel report generation
- **Google AI**: AI-powered features integration
- **BeautifulSoup4**: Web scraping and data parsing

## Project Information

- **Current Version**: 2025.06.19 (admin-0.0.1A)
- **Last Updated**: June 19th, 2025
- **Available Modules**: SAMS, SASM, DNOC, Mark Attendance, Admin Module
- **Platform**: Web-based (Mobile & Desktop Responsive)
- **Status**: Ready for Commercial Use
- **Support Email**: help.acadx@gmail.com

## System Modules Overview

ACADX features comprehensive modules such as:
1. **SAMS** (Student Attendance Management System)
2. **SASM** (Student Academic Score Management)
3. **DNOC** (Digital No Objection Certificate)
4. **Mark Attendance** - Quick mobile attendance marking
5. **Admin Module** - Centralized control and management

Each module is designed with a user-friendly interface to streamline educational and administrative operations.

## Project Structure

```
ACADX/
├── ABOUT/                  # About module
├── ACADX/                  # Core Django settings and configuration
├── ACADX_ADMIN/            # Admin panel customization
├── ACADX_templates/        # Shared templates
├── AUTH/                   # Authentication module
├── Data/                   # Database scripts and configurations
│   ├── erp_core.sql       # Database schema and sample data
│   ├── db_info.json       # Database configuration
│   ├── acadx.json         # Application metadata
│   └── acadx.version.json # Version information
├── DDFM/                   # Dynamic Data Fetch Management
├── DNOC/                   # Digital No Dues & Clearance
├── HOME/                   # Home/Dashboard module
├── LOGOUT/                 # Logout functionality
├── MARK_ATTENDANCE/        # Attendance marking interface
├── SAMS/                   # Student Attendance Management (Faculty)
├── SAMS2/                  # SAMS Version 2
├── SASM/                   # Academic Score Management
├── STUDENT_DNOC/           # Student DNOC interface
├── STUDENT_LOGIN/          # Student login portal
├── STUDENT_LOGOUT/         # Student logout
├── STUDENT_SAMS/           # Student attendance view
├── STUDENT_SAMS2/          # Student SAMS V2
├── STUDENT_SASM/           # Student score view
├── manage.pyw              # Django management script
└── req.txt                 # Python dependencies
```

## Database Structure

The system uses MySQL database named `erp_core` with the following key tables:

### Core Tables
- **amscore**: Attendance management scores and records
- **centralsubject**: Central subject registry
- **corelog**: System activity logs
- **ddfmdata**: Dynamic data fetch management data
- **student_login_data**: Student authentication data

### Faculty Tables
- **facw4a**, **facw5a**, **facw6a**: Faculty data by year/division

### Student Tables (by Year and Class)
- **fycwa**: First Year Computer/Electronics students
- **sycwa**: Second Year students
- **tycwa**: Third Year students

### Subject-specific Tables
Tables for different subjects and batches with MSBTE format support (D3, D5, etc.)

### DNOC Tables
Digital No Objection Certificate tables for subject-wise and division-wise clearances

### Authentication Tables (Django Default)
- **auth_user**: User accounts
- **auth_group**: User groups
- **auth_permission**: Permissions
- **django_session**: Session management

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- MySQL Server 5.7 or higher (or MariaDB 10.4+)
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone the Repository
```bash
git clone https://github.com/tusharneje-07/acadx-public.git
cd acadx-public
```

### Step 2: Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r req.txt
```

### Step 4: Database Setup

#### 4.1 Create MySQL Database
```sql
CREATE DATABASE erp_core;
```

#### 4.2 Import Database Schema
```bash
mysql -u root -p erp_core < Data/erp_core.sql
```

### Step 5: Environment Configuration

Create a `.env` file in the `ACADX/` directory:

```env
# Django Secret Key
SECRET_KEY=your-secret-key-here

# Debug Mode (True for development, False for production)
DEBUG=True

# Allowed Hosts (comma-separated)
ALLOWED_HOSTS=localhost,127.0.0.1

# CSRF Trusted Origins (comma-separated)
CSRF_TRUSTED_ORIGINS=http://localhost,http://127.0.0.1

# Database Configuration
DB_NAME=erp_core
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
```

### Step 6: Run Migrations
```bash
python manage.pyw migrate
```

### Step 7: Create Superuser (Admin)
```bash
python manage.pyw createsuperuser
```

### Step 8: Collect Static Files
```bash
python manage.pyw collectstatic
```

### Step 9: Run Development Server
```bash
python manage.pyw runserver
```

The application will be available at `http://localhost:8000`

## User Roles & Access

### Faculty/Staff Users
- **HODs (Heads of Department)**: Full access to department data
- **Faculty Members**: Subject-wise access for attendance and grading
- **Lab Assistants**: Practical session management
- **Administrative Staff**: Student records and DNOC processing

### Student Users
- **Students**: View attendance, grades, and DNOC status
- **Self-service Portal**: Access to personal academic records

## Usage Guide

### For Faculty

#### Marking Attendance
1. Login to the faculty portal
2. Navigate to SAMS (Student Attendance Management)
3. Select subject, batch, and date
4. Mark attendance for students (Present/Absent)
5. Submit and generate reports

#### Managing Scores
1. Access SASM (Academic Score Management)
2. Select subject and assessment type
3. Enter or update student scores
4. Generate MSBTE-compatible reports

#### Processing DNOC
1. Open DNOC module
2. Review pending clearance requests
3. Approve or request modifications
4. Forward to next level if required

### For Students

#### Viewing Attendance
1. Login to student portal
2. Navigate to Student SAMS
3. View subject-wise attendance percentage
4. Download attendance reports

#### Checking Scores
1. Access Student SASM
2. View scores by subject and assessment
3. Track overall academic performance

#### DNOC Status
1. Open Student DNOC
2. Submit clearance request
3. Track approval status across departments

## Features in Detail

### Report Generation
- **PDF Reports**: Professional formatted PDF documents
- **Excel Exports**: Detailed data in spreadsheet format
- **Batch Processing**: Generate reports for entire classes
- **Custom Filters**: Filter by date range, subject, batch

### Mobile Accessibility
- **Responsive Design**: Works seamlessly on mobile devices
- **WhatsApp Integration**: Share reports directly via WhatsApp
- **QR Code Support**: Quick attendance marking with QR codes

### Data Security
- **User Authentication**: Secure login system
- **Role-based Access**: Permission-based feature access
- **Session Management**: Automatic session timeout
- **Data Encryption**: Secure password storage

## API Endpoints (if applicable)

The system currently operates as a monolithic Django application. REST API endpoints can be added using Django REST Framework if needed.

## Development

### Running Tests
```bash
python manage.pyw test
```

### Code Style
The project follows PEP 8 coding standards for Python code.

### Contributing
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Troubleshooting

### Database Connection Issues
- Verify MySQL service is running
- Check database credentials in `.env` file
- Ensure `erp_core` database exists

### Import Errors
- Ensure all dependencies are installed: `pip install -r req.txt`
- Activate virtual environment before running

### Static Files Not Loading
- Run `python manage.pyw collectstatic`
- Check `STATIC_ROOT` setting in `settings.py`

### Migration Errors
- Delete all migration files except `__init__.py`
- Run `python manage.pyw makemigrations`
- Run `python manage.pyw migrate`

## Credits & Team

### Development Team
- **Tushar Neje**: System Design, Architecture, Backend Development (Python Django), Database Design & Development (MySQL)
- **Neha Patil**: Frontend Development (HTML, CSS, Bootstrap, JavaScript)
### Support & Contributions
- **Hrusheekesh Neje**: UX/UI Design & Suggestions [![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin)](https://www.linkedin.com/in/hrusheekesh-neje-83624419b/)
- **Vivek Nagarale**: Testing & Quality Assurance [![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin)](https://www.linkedin.com/in/vivek-nagarale-530864113/)


## Support & Contact

For demo requests or support:
- **Website**: [https://tusharneje.in](https://tusharneje.in)
- **Email**: help.acadx@gmail.com

## Acknowledgments

- Built using Django Framework
- UI Template by Colorlib & Theme Wagon
- Icons and design elements from various open-source libraries
- Special thanks to all beta testers and early adopters

---

**Built with passion for education by Tushar Neje**

*"Enhancing productivity and efficiency for educational institutions"*
