# EmployeeSystem

A Django web app for managing a company's employees and managers. Logged-in users can add, view, edit and delete employees, assign them to managers by department, and register new user accounts. Built during the IT School Python course; the `materials/` folder holds my course notes on each Django concept used.

<!-- Add a screenshot of the employee list here: ![Employees](docs/employees.png) -->

## Features

- **Employees (full CRUD)** – create, list, view details, update and delete employees (name, email, age, salary, hire date, gender, manager, active status)
- **Managers** – create managers and assign them to a department (HR, IT, Sales, Marketing, Finance); each employee can be linked to a manager
- **Validation** – no duplicate emails or duplicate first + last name combinations
- **User accounts** – sign-up with an auto-generated username (e.g. `jsmith_482913`), a welcome email and an entry in an activity log; login and logout
- **Access control** – employee pages require login (`LoginRequiredMixin`)
- **Context processor** – the employee list is available in every template
- Static intro pages (IT innovation, top programming languages)

## Tech stack

| Layer | Technology |
| --- | --- |
| Backend | Python, Django 6 (generic class-based views: Create, List, Detail, Update, Delete) |
| Database | SQLite |
| Frontend | Django templates, Bootstrap, custom CSS/JS |
| Email | Django SMTP backend |

## Project structure

```
EmployeeSystem/
├── EmployeeSystem/   # settings, root URLs, context processor
├── employee/         # Employee model, forms, CRUD views
├── manager/          # Manager model and views
├── userextend/       # registration, auto-generated usernames, activity log
├── home/, intro/     # homepage and static pages
├── templates/
├── static/
└── materials/        # course notes (Romanian), one file per Django topic
```

## Getting started

```bash
git clone https://github.com/andreiz98/EmployeeSystem.git
cd EmployeeSystem/EmployeeSystem
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install django
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000, register an account, log in and go to the employee list.

**Email:** the welcome email uses SMTP. Set `EMAIL_HOST_USER` and `EMAIL_HOST_PASSWORD` for your own account (ideally from environment variables), or use `django.core.mail.backends.console.EmailBackend` to print emails to the terminal.

## What I learned

URL routing, models and migrations, ModelForms with custom validation, generic class-based views, authentication, context processors, static files and sending email from Django.

## Author

Andrei Zaharia · [LinkedIn](https://www.linkedin.com/in/andrei-z-bb2694217/) · [GitHub](https://github.com/andreiz98)
