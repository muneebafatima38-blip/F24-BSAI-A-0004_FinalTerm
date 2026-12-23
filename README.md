# CampusFix — CS3633 Finalterm Lab Assessment

Student folder: `F24_AIA_0004_Finalterm`  
Django project: `helpdesk_project`  
Django app: `tickets`

## 1. Requirements

- Python 3.10 or newer
- Git
- Internet connection during installation (Django is installed from PyPI; Bootstrap is loaded from its CDN)

## 2. Setup and run (Windows PowerShell)

Open PowerShell in this folder and run:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. The first visit redirects to the login page. Sign in with the superuser or register a normal account at `http://127.0.0.1:8000/accounts/register/`.

### Linux / macOS activation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## 3. Admin setup required by Task 1

1. Run `python manage.py migrate`. The included data migration creates the starter categories `Network` and `Hardware`, so the category dropdown is populated on a fresh database.
2. Open `http://127.0.0.1:8000/admin/` and sign in with the superuser created above. Under **Categories**, verify the two categories are present; you can add more categories here.
3. Under **Users**, add two normal users with usernames `staff1` and `student1`; set passwords and leave staff/superuser permissions off.
4. Under **Tickets**, add three tickets. Select a category, priority and reporter for each.
5. The ticket changelist displays title, priority, category, reporter and created date.

The database is intentionally not included in the ZIP because `db.sqlite3` is ignored as required by Task 4. The starter categories are created by migration; create the two normal users and three tickets through Django admin after migration.

## 4. Project workflow

1. **Project and data layer (Task 1):** `manage.py` loads `helpdesk_project.settings`; the `tickets` app defines `Category` and `Ticket`. A ticket belongs to one category (`PROTECT`, so a used category cannot be deleted) and one reporter (`CASCADE`, so deleting a user deletes their tickets). Migrations create these tables. Django admin is used to manage categories, users and tickets. `queries.txt` contains both required ORM statements.
2. **Reading tickets (Task 2):** the project URL configuration includes `tickets.urls`. `/` invokes `TicketListView` (generic `ListView`) and orders tickets newest first. Each title links to `/tickets/<pk>/`, handled by `TicketDetailView` (generic `DetailView`). Both pages extend the project-level `templates/base.html` Bootstrap layout.
3. **Creating and editing (Task 3):** the navbar's New Ticket link opens `/tickets/new/`. `TicketForm` validates the title (minimum five characters). `TicketCreateView.form_valid()` assigns the logged-in user as reporter; the form does not allow users to choose another reporter. The edit URL is `/tickets/<pk>/edit/`; `TicketUpdateView` checks ownership and raises HTTP 403 for a different logged-in user.
4. **Authentication:** built-in Django login/logout routes are included under `/accounts/`. Login is `/accounts/login/`; logout is a CSRF-protected POST from the navbar. Registration is `/accounts/register/`. Login is required for every ticket page, and successful login redirects to `/`.
5. **Interface:** the Bootstrap 5 layout is responsive and includes styled ticket cards, priority labels, forms, login and registration pages. The category dropdown is populated by the starter-category data migration.
6. **Version control (Task 4):** the `.git` directory contains four commits, one for each task. `.gitignore` excludes `.venv/`, Python cache files and `db.sqlite3`.

## 5. Useful URLs

| URL | Purpose |
|---|---|
| `/` | Ticket list (login required) |
| `/tickets/new/` | Create ticket |
| `/tickets/1/` | Ticket detail (replace 1 with a ticket ID) |
| `/tickets/1/edit/` | Edit own ticket only |
| `/accounts/register/` | Register account |
| `/accounts/login/` | Login |
| `/accounts/logout/` | Logout endpoint (POST) |
| `/admin/` | Django administration |

## 6. Run the required ORM queries

```powershell
python manage.py shell
```

Then enter the statements from `queries.txt`. To count tickets for a different category, replace `Network` with a category name that exists in admin.

## 7. Git history

The repository is initialized. View commits with:

```bash
git log --oneline
```

If you make changes, activate `.venv`, test the project, then use `git add .` and `git commit -m "Describe your change"`.
