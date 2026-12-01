from django.db import migrations, models


def add_starter_content(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    Service = apps.get_model("portfolio", "Service")
    Skill = apps.get_model("portfolio", "Skill")
    Experience = apps.get_model("portfolio", "Experience")

    Service.objects.bulk_create([
        Service(
            title="Django web applications",
            summary="Python and Django web apps built with templates, models, and Django admin.",
            description="Current focus area based on project work.",
            sort_order=1,
        ),
        Service(
            title="Responsive website interfaces",
            summary="Semantic HTML, CSS, and JavaScript layouts for desktop and mobile screens.",
            description="A practical focus on clear, responsive pages and accessible navigation.",
            sort_order=2,
        ),
        Service(
            title="Portfolio websites",
            summary="Personal portfolio pages with content that can be managed in Django admin.",
            description="An area of interest based on building this Django portfolio project.",
            sort_order=3,
        ),
    ])

    Skill.objects.bulk_create([
        Skill(name="Python", category="language", sort_order=1),
        Skill(name="Django", category="web", sort_order=2),
        Skill(name="HTML", category="web", sort_order=3),
        Skill(name="CSS", category="web", sort_order=4),
        Skill(name="JavaScript", category="web", sort_order=5),
        Skill(name="Git & GitHub", category="tools", sort_order=6),
    ])

    Project.objects.bulk_create([
        Project(
            title="Menvi Fashions",
            slug="menvi-fashions",
            summary="A Django e-commerce project for a fashion storefront.",
            description=(
                "A Django e-commerce project. Payment integration is not implemented. "
                "Repository and live demo links can be added from the admin dashboard."
            ),
            technologies="Python, Django, HTML, CSS, JavaScript",
            status="not_specified",
            is_featured=True,
            sort_order=1,
        ),
        Project(
            title="Mivzen",
            slug="mivzen",
            summary="A Django chat application that is currently in progress.",
            description=(
                "A chat app built with Django, currently in progress. "
                "Repository and live demo links can be added from the admin dashboard."
            ),
            technologies="Python, Django, HTML, CSS, JavaScript",
            status="in_progress",
            is_featured=True,
            sort_order=2,
        ),
    ])

    Experience.objects.bulk_create([
        Experience(
            title="B.E. Computer Science and Engineering",
            organization="The Kavery Engineering College",
            kind="education",
            period_label="2023–2027 · Pursuing",
            description="CGPA: 7.39",
            sort_order=1,
        ),
        Experience(
            title="AI/ML internship",
            organization="ETS Academy",
            kind="internship",
            period_label="15 days",
            description="A 15-day internship in AI/ML.",
            sort_order=2,
        ),
        Experience(
            title="Cloud Computing internship",
            organization="Fixbolt Solutions",
            kind="internship",
            period_label="15 days",
            description="A 15-day internship in Cloud Computing.",
            sort_order=3,
        ),
        Experience(
            title="Python certification",
            organization="Infosys Springboard",
            kind="certification",
            description="Python certification from Infosys Springboard.",
            sort_order=4,
        ),
    ])


def remove_starter_content(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    Service = apps.get_model("portfolio", "Service")
    Skill = apps.get_model("portfolio", "Skill")
    Experience = apps.get_model("portfolio", "Experience")
    Project.objects.filter(slug__in=["menvi-fashions", "mivzen"]).delete()
    Service.objects.filter(title__in=[
        "Django web applications",
        "Responsive website interfaces",
        "Portfolio websites",
    ]).delete()
    Skill.objects.filter(name__in=["Python", "Django", "HTML", "CSS", "JavaScript", "Git & GitHub"]).delete()
    Experience.objects.filter(organization__in=[
        "The Kavery Engineering College", "ETS Academy", "Fixbolt Solutions", "Infosys Springboard"
    ]).delete()


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="ContactMessage",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100)),
                ("email", models.EmailField(max_length=254)),
                ("subject", models.CharField(max_length=150)),
                ("message", models.TextField(max_length=5000)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("is_read", models.BooleanField(default=False)),
            ],
            options={"ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="Experience",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=140)),
                ("organization", models.CharField(max_length=140)),
                ("kind", models.CharField(choices=[("education", "Education"), ("internship", "Internship"), ("certification", "Certification"), ("experience", "Experience")], max_length=20)),
                ("period_label", models.CharField(blank=True, help_text="Use the supplied date or duration; leave blank if unknown.", max_length=80)),
                ("description", models.TextField(blank=True)),
                ("sort_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["sort_order", "title"], "verbose_name_plural": "experience and credentials"},
        ),
        migrations.CreateModel(
            name="Project",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=120)),
                ("slug", models.SlugField(blank=True, max_length=140, unique=True)),
                ("summary", models.CharField(max_length=220)),
                ("description", models.TextField()),
                ("technologies", models.CharField(help_text="Comma-separated names, for example: Django, Python, HTML", max_length=240)),
                ("status", models.CharField(choices=[("completed", "Completed"), ("in_progress", "In progress"), ("not_specified", "Status not specified")], max_length=20)),
                ("repository_url", models.URLField(blank=True)),
                ("live_url", models.URLField(blank=True)),
                ("is_featured", models.BooleanField(default=False)),
                ("sort_order", models.PositiveIntegerField(default=0)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={"ordering": ["sort_order", "-updated_at"]},
        ),
        migrations.CreateModel(
            name="Service",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=100)),
                ("summary", models.CharField(max_length=220)),
                ("description", models.TextField(blank=True)),
                ("is_active", models.BooleanField(default=True)),
                ("sort_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["sort_order", "title"], "verbose_name_plural": "services"},
        ),
        migrations.CreateModel(
            name="Skill",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=80)),
                ("category", models.CharField(choices=[("language", "Languages"), ("web", "Web development"), ("tools", "Tools")], max_length=20)),
                ("note", models.CharField(blank=True, max_length=140)),
                ("is_featured", models.BooleanField(default=True)),
                ("sort_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["sort_order", "name"]},
        ),
        migrations.RunPython(add_starter_content, remove_starter_content),
    ]
