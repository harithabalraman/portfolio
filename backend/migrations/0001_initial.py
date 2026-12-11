from django.db import migrations, models


def seed_portfolio(apps, schema_editor):
    database = schema_editor.connection.alias
    Profile = apps.get_model("backend", "PortfolioProfile")
    SkillCategory = apps.get_model("backend", "SkillCategory")
    Project = apps.get_model("backend", "Project")
    Experience = apps.get_model("backend", "Experience")
    Education = apps.get_model("backend", "Education")
    Certification = apps.get_model("backend", "Certification")

    Profile.objects.using(database).get_or_create(
        pk=1,
        defaults={
            "full_name": "Haritha",
            "brand_name": "HARITHA.DEV",
            "hero_name": "haritha",
            "hero_domain": ".dev",
            "role": "Python Developer · Django Builder",
            "terminal_label": "haritha@dev:~$",
            "terminal_status": "system ready",
            "availability": "Available for opportunities",
            "hero_description": (
                "I build scalable Django applications, REST APIs, and responsive "
                "interfaces that turn ideas into reliable digital experiences."
            ),
            "about_heading": "Turning ideas into digital experiences.",
            "about_label": "About me",
            "about_text": (
                "I’m Haritha, a Python Full Stack Developer passionate about "
                "building practical applications from database design to deployment."
            ),
            "about_extra": (
                "I enjoy Django’s structured approach, responsive interfaces, and "
                "the process of turning complex requirements into clean, maintainable features."
            ),
            "location": "Kerala, India",
            "qualification": "MVoc Graduate",
            "email": "harithabalraman@gmail.com",
            "contact_heading": "Have a project in mind?",
            "contact_message": (
                "I’m available for full-time opportunities and exciting freelance projects."
            ),
            "github_url": "https://github.com/",
            "linkedin_url": "https://www.linkedin.com/",
            "footer_note": "Made with care.",
            "skills_label": "Core expertise",
            "skills_heading": "My tech stack",
            "skills_note": (
                "Tools and technologies I use to create complete, reliable web applications."
            ),
            "projects_label": "Work",
            "projects_heading": "Featured projects",
            "projects_note": (
                "Selected applications built with a focus on usability, structure, and real-world functionality."
            ),
            "experience_label": "Career",
            "experience_heading": "Work experience",
            "education_label": "Academic background",
            "education_heading": "Education",
            "certifications_label": "Achievements",
            "certifications_heading": "Certifications & badges",
            "certifications_note": (
                "Professional training and achievements supporting my development career."
            ),
            "contact_label": "Let's connect",
        },
    )

    skills = [
        ("Languages", "Python, Java, JavaScript"),
        ("Backend", "Django, Django REST Framework"),
        ("Frontend", "HTML5, CSS3, JavaScript, Bootstrap"),
        ("Databases", "MySQL, SQLite"),
        ("Tools", "Git, GitHub, VS Code, Postman"),
        ("Deployment", "PythonAnywhere, GitHub Pages"),
    ]
    for order, (name, items) in enumerate(skills):
        SkillCategory.objects.using(database).get_or_create(
            name=name,
            defaults={"items": items, "display_order": order},
        )

    projects = [
        (
            "Hospital Management",
            "End-to-end appointment and patient management with role-based dashboards.",
            "Python, Django, MySQL",
            0,
        ),
        (
            "Developer Portfolio",
            "A dynamic portfolio and content dashboard for managing projects.",
            "Django, REST API, SQLite",
            1,
        ),
    ]
    for title, description, technologies, order in projects:
        Project.objects.using(database).get_or_create(
            title=title,
            defaults={
                "description": description,
                "technologies": technologies,
                "display_order": order,
                "is_featured": True,
            },
        )

    Experience.objects.using(database).get_or_create(
        role="Python Full Stack Developer Intern",
        company="Zoople Technologies",
        defaults={
            "location": "Kerala",
            "period": "2025 — 2026",
            "display_order": 0,
        },
    )

    education = [
        ("Master of Vocation", "Postgraduate vocational degree", 0),
        ("Bachelor of Vocation", "Undergraduate vocational degree", 1),
    ]
    for qualification, description, order in education:
        Education.objects.using(database).get_or_create(
            qualification=qualification,
            defaults={
                "description": description,
                "display_order": order,
            },
        )

    Certification.objects.using(database).get_or_create(
        name="Python Full Stack Development",
        defaults={
            "issuer": "Zoople Technologies",
            "details": "Professional certification",
            "display_order": 0,
        },
    )


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="PortfolioProfile",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("full_name", models.CharField(default="Haritha", max_length=100)),
                ("brand_name", models.CharField(default="HARITHA.DEV", max_length=100)),
                ("hero_name", models.CharField(default="haritha", max_length=100)),
                ("hero_domain", models.CharField(default=".dev", max_length=40)),
                (
                    "role",
                    models.CharField(
                        default="Python Developer · Django Builder", max_length=150
                    ),
                ),
                (
                    "terminal_label",
                    models.CharField(default="haritha@dev:~$", max_length=100),
                ),
                (
                    "terminal_status",
                    models.CharField(default="system ready", max_length=100),
                ),
                (
                    "availability",
                    models.CharField(
                        default="Available for opportunities", max_length=100
                    ),
                ),
                (
                    "hero_description",
                    models.TextField(
                        default=(
                            "I build scalable Django applications, REST APIs, and "
                            "responsive interfaces that turn ideas into reliable "
                            "digital experiences."
                        )
                    ),
                ),
                (
                    "about_heading",
                    models.CharField(
                        default="Turning ideas into digital experiences.",
                        max_length=200,
                    ),
                ),
                (
                    "about_label",
                    models.CharField(default="About me", max_length=100),
                ),
                (
                    "about_text",
                    models.TextField(
                        default=(
                            "I’m Haritha, a Python Full Stack Developer passionate "
                            "about building practical applications from database "
                            "design to deployment."
                        )
                    ),
                ),
                (
                    "about_extra",
                    models.TextField(
                        blank=True,
                        default=(
                            "I enjoy Django’s structured approach, responsive "
                            "interfaces, and the process of turning complex "
                            "requirements into clean, maintainable features."
                        ),
                    ),
                ),
                ("location", models.CharField(default="Kerala, India", max_length=150)),
                (
                    "qualification",
                    models.CharField(default="MVoc Graduate", max_length=150),
                ),
                (
                    "email",
                    models.EmailField(
                        default="harithabalraman@gmail.com", max_length=254
                    ),
                ),
                (
                    "contact_heading",
                    models.CharField(default="Have a project in mind?", max_length=200),
                ),
                (
                    "contact_message",
                    models.CharField(
                        default=(
                            "I’m available for full-time opportunities and exciting "
                            "freelance projects."
                        ),
                        max_length=300,
                    ),
                ),
                (
                    "github_url",
                    models.URLField(blank=True, default="https://github.com/"),
                ),
                (
                    "linkedin_url",
                    models.URLField(blank=True, default="https://www.linkedin.com/"),
                ),
                ("footer_note", models.CharField(default="Made with care.", max_length=150)),
                (
                    "skills_label",
                    models.CharField(default="Core expertise", max_length=100),
                ),
                (
                    "skills_heading",
                    models.CharField(default="My tech stack", max_length=150),
                ),
                (
                    "skills_note",
                    models.CharField(
                        default=(
                            "Tools and technologies I use to create complete, "
                            "reliable web applications."
                        ),
                        max_length=250,
                    ),
                ),
                ("projects_label", models.CharField(default="Work", max_length=100)),
                (
                    "projects_heading",
                    models.CharField(default="Featured projects", max_length=150),
                ),
                (
                    "projects_note",
                    models.CharField(
                        default=(
                            "Selected applications built with a focus on usability, "
                            "structure, and real-world functionality."
                        ),
                        max_length=250,
                    ),
                ),
                (
                    "experience_label",
                    models.CharField(default="Career", max_length=100),
                ),
                (
                    "experience_heading",
                    models.CharField(default="Work experience", max_length=150),
                ),
                (
                    "education_label",
                    models.CharField(
                        default="Academic background", max_length=100
                    ),
                ),
                (
                    "education_heading",
                    models.CharField(default="Education", max_length=150),
                ),
                (
                    "certifications_label",
                    models.CharField(default="Achievements", max_length=100),
                ),
                (
                    "certifications_heading",
                    models.CharField(
                        default="Certifications & badges", max_length=150
                    ),
                ),
                (
                    "certifications_note",
                    models.CharField(
                        default=(
                            "Professional training and achievements supporting my "
                            "development career."
                        ),
                        max_length=250,
                    ),
                ),
                (
                    "contact_label",
                    models.CharField(default="Let's connect", max_length=100),
                ),
            ],
            options={"verbose_name": "portfolio profile"},
        ),
        migrations.CreateModel(
            name="SkillCategory",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("name", models.CharField(max_length=100)),
                (
                    "items",
                    models.CharField(
                        help_text="Separate skills with commas.", max_length=300
                    ),
                ),
                ("display_order", models.PositiveIntegerField(default=0)),
            ],
            options={
                "verbose_name_plural": "skill categories",
                "ordering": ["display_order", "name"],
            },
        ),
        migrations.CreateModel(
            name="Project",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("title", models.CharField(max_length=150)),
                ("description", models.TextField()),
                (
                    "technologies",
                    models.CharField(
                        help_text="Separate technologies with commas.", max_length=300
                    ),
                ),
                ("url", models.URLField(blank=True)),
                ("image_url", models.URLField(blank=True)),
                ("display_order", models.PositiveIntegerField(default=0)),
                ("is_featured", models.BooleanField(default=True)),
            ],
            options={"ordering": ["display_order", "title"]},
        ),
        migrations.CreateModel(
            name="Experience",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("role", models.CharField(max_length=150)),
                ("company", models.CharField(max_length=150)),
                ("location", models.CharField(blank=True, max_length=150)),
                ("period", models.CharField(max_length=100)),
                ("description", models.TextField(blank=True)),
                ("display_order", models.PositiveIntegerField(default=0)),
            ],
            options={
                "verbose_name_plural": "experience",
                "ordering": ["display_order", "role"],
            },
        ),
        migrations.CreateModel(
            name="Education",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("qualification", models.CharField(max_length=150)),
                ("institution", models.CharField(blank=True, max_length=150)),
                ("description", models.CharField(blank=True, max_length=250)),
                ("period", models.CharField(blank=True, max_length=100)),
                ("display_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["display_order", "qualification"]},
        ),
        migrations.CreateModel(
            name="Certification",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("name", models.CharField(max_length=150)),
                ("issuer", models.CharField(blank=True, max_length=150)),
                ("details", models.CharField(blank=True, max_length=250)),
                ("display_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["display_order", "name"]},
        ),
        migrations.RunPython(seed_portfolio, migrations.RunPython.noop),
    ]
