from django.db import models


class PortfolioProfile(models.Model):
    full_name = models.CharField(max_length=100, default="Haritha")
    brand_name = models.CharField(max_length=100, default="HARITHA.DEV")
    hero_name = models.CharField(max_length=100, default="haritha")
    hero_domain = models.CharField(max_length=40, default=".dev")
    role = models.CharField(max_length=150, default="Python Developer · Django Builder")
    terminal_label = models.CharField(max_length=100, default="haritha@dev:~$")
    terminal_status = models.CharField(max_length=100, default="system ready")
    availability = models.CharField(
        max_length=100, default="Available for opportunities"
    )
    hero_description = models.TextField(
        default=(
            "I build scalable Django applications, REST APIs, and responsive "
            "interfaces that turn ideas into reliable digital experiences."
        )
    )
    about_heading = models.CharField(
        max_length=200, default="Turning ideas into digital experiences."
    )
    about_label = models.CharField(max_length=100, default="About me")
    about_text = models.TextField(
        default=(
            "I’m Haritha, a Python Full Stack Developer passionate about building "
            "practical applications from database design to deployment."
        )
    )
    about_extra = models.TextField(
        blank=True,
        default=(
            "I enjoy Django’s structured approach, responsive interfaces, and the "
            "process of turning complex requirements into clean, maintainable features."
        ),
    )
    location = models.CharField(max_length=150, default="Kerala, India")
    qualification = models.CharField(max_length=150, default="MVoc Graduate")
    email = models.EmailField(default="harithabalraman@gmail.com")
    contact_heading = models.CharField(
        max_length=200, default="Have a project in mind?"
    )
    contact_message = models.CharField(
        max_length=300,
        default="I’m available for full-time opportunities and exciting freelance projects.",
    )
    github_url = models.URLField(blank=True, default="https://github.com/")
    linkedin_url = models.URLField(blank=True, default="https://www.linkedin.com/")
    footer_note = models.CharField(max_length=150, default="Made with care.")
    skills_label = models.CharField(max_length=100, default="Core expertise")
    skills_heading = models.CharField(max_length=150, default="My tech stack")
    skills_note = models.CharField(
        max_length=250,
        default="Tools and technologies I use to create complete, reliable web applications.",
    )
    projects_label = models.CharField(max_length=100, default="Work")
    projects_heading = models.CharField(max_length=150, default="Featured projects")
    projects_note = models.CharField(
        max_length=250,
        default="Selected applications built with a focus on usability, structure, and real-world functionality.",
    )
    experience_label = models.CharField(max_length=100, default="Career")
    experience_heading = models.CharField(max_length=150, default="Work experience")
    education_label = models.CharField(
        max_length=100, default="Academic background"
    )
    education_heading = models.CharField(max_length=150, default="Education")
    certifications_label = models.CharField(max_length=100, default="Achievements")
    certifications_heading = models.CharField(
        max_length=150, default="Certifications & badges"
    )
    certifications_note = models.CharField(
        max_length=250,
        default="Professional training and achievements supporting my development career.",
    )
    contact_label = models.CharField(max_length=100, default="Let's connect")

    class Meta:
        verbose_name = "portfolio profile"

    def __str__(self):
        return self.full_name


class SkillCategory(models.Model):
    name = models.CharField(max_length=100)
    items = models.CharField(
        max_length=300, help_text="Separate skills with commas."
    )
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name_plural = "skill categories"
        ordering = ["display_order", "name"]

    def __str__(self):
        return self.name

    @property
    def item_list(self):
        return [item.strip() for item in self.items.split(",") if item.strip()]


class Project(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    technologies = models.CharField(
        max_length=300, help_text="Separate technologies with commas."
    )
    url = models.URLField(blank=True)
    image_url = models.URLField(blank=True)
    display_order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "title"]

    def __str__(self):
        return self.title

    @property
    def technology_list(self):
        return [
            technology.strip()
            for technology in self.technologies.split(",")
            if technology.strip()
        ]


class Experience(models.Model):
    role = models.CharField(max_length=150)
    company = models.CharField(max_length=150)
    location = models.CharField(max_length=150, blank=True)
    period = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name_plural = "experience"
        ordering = ["display_order", "role"]

    def __str__(self):
        return f"{self.role} — {self.company}"


class Education(models.Model):
    qualification = models.CharField(max_length=150)
    institution = models.CharField(max_length=150, blank=True)
    description = models.CharField(max_length=250, blank=True)
    period = models.CharField(max_length=100, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "qualification"]

    def __str__(self):
        return self.qualification


class Certification(models.Model):
    name = models.CharField(max_length=150)
    issuer = models.CharField(max_length=150, blank=True)
    details = models.CharField(max_length=250, blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "name"]

    def __str__(self):
        return self.name
