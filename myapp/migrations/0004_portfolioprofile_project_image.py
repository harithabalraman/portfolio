from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("myapp", "0003_seed_portfolio_content"),
    ]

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
                (
                    "title",
                    models.CharField(
                        default="Python Full Stack Developer", max_length=150
                    ),
                ),
                ("hero_intro", models.CharField(default="Hi, I am", max_length=100)),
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
                        default="Junior developer who ships real things.",
                        max_length=200,
                    ),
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
                (
                    "email",
                    models.EmailField(
                        default="harithabalraman@gmail.com", max_length=254
                    ),
                ),
                ("location", models.CharField(default="Kerala, India", max_length=150)),
                (
                    "qualification",
                    models.CharField(default="MVoc Graduate", max_length=150),
                ),
                ("profile_photo", models.ImageField(blank=True, upload_to="profile/")),
            ],
            options={"verbose_name": "portfolio profile"},
        ),
        migrations.AddField(
            model_name="project",
            name="image",
            field=models.ImageField(blank=True, upload_to="projects/"),
        ),
    ]
