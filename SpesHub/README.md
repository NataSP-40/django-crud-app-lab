# SpesHub

**SpesHub** is a Django-based job marketplace application that enables users to post job listings, build their skills profile, and match their qualifications against job requirements. Users can discover opportunities based on skill alignment and associate their skills with relevant positions.

## Overview

SpesHub is a CRUD application that enables users to:

- Create and manage job postings with specific requirements
- Build and maintain a personal skills profile
- Discover job matches based on skill alignment
- Associate skills with job opportunities

---

## Tech Stack

- **Backend**: Django 5.2+
- **Database**: SQLite (db.sqlite3)
- **Frontend**: HTML5, CSS3, Django Templates
- **Package Management**: Pipenv
- **Python Version**: 3.x

---

## Getting Started

### Prerequisites

- Python 3.x installed
- pip and pipenv installed
- Git (optional, for cloning)

### Installation

1. **Clone or navigate to the project directory**

   ```bash
   cd SpesHub
   ```

2. **Install dependencies using Pipenv**

   ```bash
   pipenv install
   ```

3. **Activate the virtual environment**

   ```bash
   pipenv shell
   ```

4. **Run migrations**

   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (optional, for admin access)**

   ```bash
   python manage.py createsuperuser
   ```

6. **Start the development server**

   ```bash
   python manage.py runserver
   ```

7. **Visit the application**
   - Open your browser and navigate to `http://localhost:8000`
   - Admin panel: `http://localhost:8000/admin`

---

## File Structure

```
SpesHub/
├── manage.py                 # Django management script
├── db.sqlite3               # SQLite database
├── Pipfile                  # Pipenv dependencies
├── README.md                # This file
│
├── SpesHub/                 # Project settings directory
│   ├── __init__.py
│   ├── settings.py          # Django settings configuration
│   ├── urls.py              # Main URL configuration
│   ├── asgi.py              # ASGI configuration
│   ├── wsgi.py              # WSGI configuration
│   └── __pycache__/
│
└── main_app/                # Main application directory
    ├── models.py            # Database models (JobModel, MySkills, JobRequirements)
    ├── views.py             # View functions and classes
    ├── urls.py              # App URL patterns
    ├── forms.py             # Django forms
    ├── admin.py             # Django admin configuration
    ├── apps.py              # App configuration
    ├── tests.py             # Unit tests
    │
    ├── migrations/          # Database migrations
    │   ├── 0001_initial.py
    │   ├── 0002_alter_jobmodel_apply_link.py
    │   ├── ... (additional migrations)
    │   └── __pycache__/
    │
    ├── static/              # Static files
    │   ├── css/
    │   │   ├── base.css
    │   │   ├── form.css
    │   │   ├── home.css
    │   │   ├── jobs/
    │   │   │   ├── job-detail.css
    │   │   │   ├── job-index.css
    │   │   │   └── match-results.css
    │   │   └── skills/
    │   │       ├── myskills-detail.css
    │   │       └── myskills-index.css
    │   └── images/          # Logo and image assets
    │
    └── templates/           # HTML templates
        ├── base.html        # Base template with navigation and footer
        ├── home.html        # Home page
        ├── about.html       # About page
        ├── signup.html      # User signup
        ├── footer.html      # Footer (inlined in base.html)
        │
        ├── jobs/
        │   ├── index.html   # Job listings page
        │   ├── detail.html  # Individual job detail
        │   └── match_results.html  # Skill match results
        │
        ├── main_app/
        │   ├── jobmodel_form.html  # Job creation/edit form
        │   ├── jobmodel_confirm_delete.html  # Job deletion confirmation
        │   ├── myskills_form.html  # Skill creation/edit form
        │   ├── myskills_list.html  # User's skills list
        │   ├── myskills_detail.html  # Skill detail view
        │   └── myskills_confirm_delete.html  # Skill deletion confirmation
        │
        └── registration/
            ├── login.html   # User login
            └── signup.html  # User signup

```

---

## Routing

### Main URL Configuration (`SpesHub/urls.py`)

All app URLs are mounted at the root via: `path('', include('main_app.urls'))`

### Application Routes (`main_app/urls.py`)

#### Authentication

- `GET /` - Home page (Home view)
- `GET/POST /accounts/signup/` - User signup
- `GET/POST /accounts/login/` - User login
- `GET /accounts/logout/` - User logout
- `GET /about/` - About page

#### Jobs

- `GET /all-jobs/` - List all job postings
- `GET /jobs/<int:job_id>/` - View specific job details
- `GET/POST /jobs/create/` - Create new job posting
- `POST /jobs/<int:pk>/update/` - Update existing job
- `POST /jobs/<int:pk>/delete/` - Delete job posting
- `POST /jobs/<int:job_id>/add-requirement/` - Add job requirement
- `GET/POST /jobs/<int:job_id>/associate-skill/<int:skill_id>/` - Associate skill with job
- `GET /jobs/<int:job_id>/remove-skill/<int:skill_id>/` - Remove skill from job
- `GET /jobs/<int:job_id>/matches/` - View skill matches for job

#### Skills (MySkills)

- `GET/POST /myskills/create/` - Create new skill
- `GET /myskills/` - List user's skills
- `GET /myskills/<int:pk>/` - View skill details
- `POST /myskills/<int:pk>/update/` - Update skill
- `POST /myskills/<int:pk>/delete/` - Delete skill

---

## Project Roadmap

### Phase 1: Core Features (Complete)

- [x] User authentication and registration
- [x] Job posting CRUD operations
- [x] Skills profile management
- [x] Job requirements definition
- [x] Skill-job association

### Phase 2: Enhancement (In Progress)

- [ ] Improved skill matching algorithm
- [ ] User messaging system
- [ ] Job application tracking
- [ ] Notifications system
- [ ] Search and filtering optimization

### Phase 3: Advanced Features (Planned)

- [ ] User profile customization
- [ ] Job recommendations engine
- [ ] Analytics dashboard for recruiters
- [ ] API endpoints (REST framework)
- [ ] Mobile-responsive design improvements

---

## Contributing

Contributions are welcome! Please follow these guidelines:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/YourFeature`)
3. **Commit** your changes (`git commit -m 'Add YourFeature'`)
4. **Push** to the branch (`git push origin feature/YourFeature`)
5. **Submit** a Pull Request

### Code Standards

- Follow PEP 8 for Python code
- Write meaningful commit messages
- Test your changes before submitting
- Document new features or changes

---

## Support

For issues, questions, or suggestions, please open an issue in the project repository.

**Developed by:** Natalia Pricop
