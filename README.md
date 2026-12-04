# VINITH.DEV — Django portfolio

A responsive, dark developer portfolio for Vinith E. It uses Django templates, SQLite locally, PostgreSQL on Vercel, and Django admin. Initial content comes only from the details supplied for the portfolio; contact details and social URLs are blank until configured.

## Run it in VS Code on Windows

1. Install Python 3.10 or newer and VS Code. In VS Code, install the **Python** extension and open this `VINITH.DEV` folder.
2. Open **Terminal → New Terminal**. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again.

3. Install the dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Make a local environment file and edit it if needed:

   ```powershell
   Copy-Item .env.example .env
   ```

   The included values are for local development only. Leave the optional contact fields empty until you decide which details to publish.

5. Create the database tables and starter portfolio content:

   ```powershell
   python manage.py migrate
   ```

6. Create the private dashboard login:

   ```powershell
   python manage.py createsuperuser
   ```

   Follow the prompts for a username, optional email, and password. Keep this login private.

7. Start the local website:

   ```powershell
   python manage.py runserver
   ```

   Open <http://127.0.0.1:8000/>. The authenticated dashboard is at <http://127.0.0.1:8000/admin/>. Stop the server with **Ctrl+C**.

### VS Code interpreter

If VS Code does not select the virtual environment automatically, press **Ctrl+Shift+P**, choose **Python: Select Interpreter**, and select `.venv\Scripts\python.exe`.

## Pages

- Home — introduction, featured projects, skills, and focus areas.
- About — student profile and current learning focus.
- Services — portfolio focus areas, written as current project interests.
- Skills — skills grouped by type, without invented proficiency ratings.
- Projects — Menvi Fashions and Mivzen, including their accurate status.
- Experience — education, internships, and certification.
- Contact — validated form; submitted messages are stored in the private Django admin.

## Dashboard and content editing

Sign in at `/admin/` with the superuser account you created. Add or update Projects, Services, Skills, and Experience entries there. Use the sort-order fields to control display order. Project links are optional and stay hidden until you add real URLs. Contact messages are visible only to authenticated staff; mark them read from the message list.

The site does not seed testimonials. Add only real testimonials after getting permission to publish them.

## Contact details and social links

Edit `.env` and fill any values you want to publish:

```text
PORTFOLIO_EMAIL=
PORTFOLIO_PHONE=
PORTFOLIO_LOCATION=
PORTFOLIO_GITHUB_URL=
PORTFOLIO_LINKEDIN_URL=
```

Save `.env` and restart the server. These are display settings; the contact form saves messages to the dashboard and does not send email. Email delivery can be configured later if desired.

## Useful Django commands

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

`makemigrations` records model changes as migration files. `migrate` applies those changes to the database. The first migration inserts the starter content, so it appears as soon as migrations finish.

## Vercel production database

Vercel runs Django as a serverless function, so the deployment's SQLite file is not a writable, persistent database. Connect a PostgreSQL database before deploying this project:

1. In the Vercel project, open **Storage** or the **Marketplace** and add the Neon Postgres integration. Choose its Free plan and connect it to `vinith-dev`.
2. Confirm that the Production environment receives `DATABASE_URL` and `DATABASE_URL_UNPOOLED` from the integration. The app uses the pooled URL for requests and the direct URL for migrations.
3. Keep these Django variables in the Vercel Production environment: `DJANGO_DEBUG=False`, `DJANGO_ALLOWED_HOSTS=vinith-dev.vercel.app`, and `DJANGO_CSRF_TRUSTED_ORIGINS=https://vinith-dev.vercel.app`. Keep `DJANGO_SECRET_KEY` private.
4. Push to the `main` branch. `pyproject.toml` runs Django migrations during the Vercel build.
5. To create the production admin login, install the Vercel CLI, link this folder to the `vinith-dev` project with `vercel link`, then run `vercel env run -e production -- python manage.py createsuperuser` from this folder. This command uses Production variables without writing them to a local `.env` file.

The project also accepts `POSTGRES_URL` and `POSTGRES_URL_NON_POOLING` for compatible Postgres integrations. Preview deployments need their own database branch or variables before they can run migrations.

## Before deployment

`runserver` and the included SQLite database are for local development. Before making the site public, use a production web server and database, set a long random private `DJANGO_SECRET_KEY`, set `DJANGO_DEBUG=False`, set `DJANGO_ALLOWED_HOSTS` to the exact hostnames, configure HTTPS and `DJANGO_CSRF_TRUSTED_ORIGINS`, and store environment secrets outside source control. Collect and serve static files with the hosting platform, back up the production database, and run `python manage.py check --deploy` against production settings. Never reuse the local development secret or publish `.env`.

The settings refuse to start in production mode when the development secret or missing host list is detected. Review Django’s [deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/) before launch.

## Project map

```text
config/                  Django settings and URL/WSGI/ASGI entry points
portfolio/models.py      Editable project, service, skill, timeline, and message models
portfolio/admin.py       Authenticated admin dashboard configuration
portfolio/forms.py       Contact form validation and spam honeypot
portfolio/views.py       Page rendering and contact form handling
portfolio/migrations/    Database schema and truthful starter content
templates/portfolio/     Home, About, Services, Skills, Projects, Experience, Contact
static/css/site.css      Responsive dark theme
static/js/site.js        Accessible mobile navigation
```
