from django import forms

from myapp.models import ResumeDocument

from .models import (
    Certification,
    Education,
    Experience,
    PortfolioProfile,
    Project,
    SkillCategory,
)


class DashboardModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            widget_class = (
                "dashboard-checkbox"
                if getattr(field.widget, "input_type", None) == "checkbox"
                else "dashboard-field"
            )
            field.widget.attrs["class"] = widget_class
            if isinstance(field.widget, forms.Textarea):
                field.widget.attrs.setdefault("rows", 4)


class PortfolioProfileForm(DashboardModelForm):
    class Meta:
        model = PortfolioProfile
        fields = [
            "full_name",
            "brand_name",
            "hero_name",
            "hero_domain",
            "role",
            "terminal_label",
            "terminal_status",
            "availability",
            "hero_description",
            "about_heading",
            "about_label",
            "about_text",
            "about_extra",
            "location",
            "qualification",
            "email",
            "contact_heading",
            "contact_message",
            "github_url",
            "linkedin_url",
            "footer_note",
            "skills_label",
            "skills_heading",
            "skills_note",
            "projects_label",
            "projects_heading",
            "projects_note",
            "experience_label",
            "experience_heading",
            "education_label",
            "education_heading",
            "certifications_label",
            "certifications_heading",
            "certifications_note",
            "contact_label",
        ]
        widgets = {
            "hero_description": forms.Textarea,
            "about_text": forms.Textarea,
            "about_extra": forms.Textarea,
            "contact_message": forms.Textarea,
            "skills_note": forms.Textarea,
            "projects_note": forms.Textarea,
            "certifications_note": forms.Textarea,
        }


class SkillCategoryForm(DashboardModelForm):
    class Meta:
        model = SkillCategory
        fields = ["name", "items", "display_order"]


class ProjectForm(DashboardModelForm):
    class Meta:
        model = Project
        fields = [
            "title",
            "description",
            "technologies",
            "url",
            "image_url",
            "display_order",
            "is_featured",
        ]
        widgets = {"description": forms.Textarea}


class ExperienceForm(DashboardModelForm):
    class Meta:
        model = Experience
        fields = [
            "role",
            "company",
            "location",
            "period",
            "description",
            "display_order",
        ]
        widgets = {"description": forms.Textarea}


class EducationForm(DashboardModelForm):
    class Meta:
        model = Education
        fields = [
            "qualification",
            "institution",
            "description",
            "period",
            "display_order",
        ]


class CertificationForm(DashboardModelForm):
    class Meta:
        model = Certification
        fields = ["name", "issuer", "details", "display_order"]


class ResumeDocumentForm(DashboardModelForm):
    class Meta:
        model = ResumeDocument
        fields = ["file"]
