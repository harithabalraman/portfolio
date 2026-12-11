from functools import wraps
from urllib.parse import urlsplit

from django.contrib import messages
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from myapp.models import ResumeDocument

from .forms import (
    CertificationForm,
    EducationForm,
    ExperienceForm,
    PortfolioProfileForm,
    ProjectForm,
    ResumeDocumentForm,
    SkillCategoryForm,
)
from .models import (
    Certification,
    Education,
    Experience,
    PortfolioProfile,
    Project,
    SkillCategory,
)


def local_only(view):
    @wraps(view)
    def wrapped(request, *args, **kwargs):
        remote_addr = request.META.get("REMOTE_ADDR", "")
        hostname = urlsplit(f"//{request.get_host()}").hostname
        if remote_addr not in {"127.0.0.1", "::1"} or hostname not in {
            "localhost",
            "127.0.0.1",
            "::1",
        }:
            raise Http404("The editor is available only on this computer.")
        return view(request, *args, **kwargs)

    return wrapped


SECTION_CONFIG = {
    "skills": {
        "title": "Skills",
        "singular": "skill category",
        "model": SkillCategory,
        "form": SkillCategoryForm,
    },
    "projects": {
        "title": "Projects",
        "singular": "project",
        "model": Project,
        "form": ProjectForm,
    },
    "experience": {
        "title": "Experience",
        "singular": "experience",
        "model": Experience,
        "form": ExperienceForm,
    },
    "education": {
        "title": "Education",
        "singular": "education entry",
        "model": Education,
        "form": EducationForm,
    },
    "certifications": {
        "title": "Certifications",
        "singular": "certification",
        "model": Certification,
        "form": CertificationForm,
    },
    "resume": {
        "title": "Resume PDF",
        "singular": "resume",
        "model": ResumeDocument,
        "form": ResumeDocumentForm,
    },
}


def _profile():
    profile, _ = PortfolioProfile.objects.get_or_create(pk=1)
    return profile


def home(request):
    profile = _profile()
    skills = SkillCategory.objects.all()
    projects = Project.objects.filter(is_featured=True)
    return render(
        request,
        "myapp/home.html",
        {
            "profile": profile,
            "skills": skills,
            "projects": projects,
            "experiences": Experience.objects.all(),
            "education_entries": Education.objects.all(),
            "certifications": Certification.objects.all(),
            "skill_count": skills.count(),
            "project_count": projects.count(),
        },
    )


def resume(request):
    return render(
        request,
        "myapp/resume.html",
        {
            "profile": _profile(),
            "resume_document": ResumeDocument.objects.first(),
        },
    )


def download_resume(request):
    resume_document = ResumeDocument.objects.first()
    if resume_document is None:
        raise Http404("No resume has been uploaded.")

    filename = resume_document.file.name.rsplit("/", 1)[-1]
    return FileResponse(
        resume_document.file.open("rb"),
        as_attachment=True,
        filename=filename,
    )


@local_only
def dashboard(request):
    sections = [
        {
            "slug": slug,
            "title": config["title"],
            "count": config["model"].objects.count(),
        }
        for slug, config in SECTION_CONFIG.items()
    ]
    return render(
        request,
        "backend/dashboard.html",
        {
            "profile": _profile(),
            "sections": sections,
        },
    )


@local_only
def dashboard_profile(request):
    profile = _profile()
    if request.method == "POST":
        form = PortfolioProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile and contact details saved.")
            return redirect("dashboard_profile")
    else:
        form = PortfolioProfileForm(instance=profile)

    return render(
        request,
        "backend/form.html",
        {
            "form": form,
            "title": "Profile and contact details",
            "cancel_url": reverse("dashboard"),
        },
    )


def _section_config(section):
    try:
        return SECTION_CONFIG[section]
    except KeyError as error:
        raise Http404("Dashboard section not found.") from error


@local_only
def dashboard_section(request, section):
    config = _section_config(section)
    return render(
        request,
        "backend/section.html",
        {
            "section": section,
            "title": config["title"],
            "singular": config["singular"],
            "items": config["model"].objects.all(),
        },
    )


@local_only
def dashboard_create(request, section):
    config = _section_config(section)
    form_data = request.POST if request.method == "POST" else None
    files = request.FILES if request.method == "POST" else None
    form = config["form"](
        form_data,
        files,
    )
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, f'{config["singular"].capitalize()} added.')
        return redirect("dashboard_section", section=section)

    return render(
        request,
        "backend/form.html",
        {
            "form": form,
            "title": f'Add {config["singular"]}',
            "cancel_url": reverse("dashboard_section", kwargs={"section": section}),
        },
    )


@local_only
def dashboard_edit(request, section, pk):
    config = _section_config(section)
    item = get_object_or_404(config["model"], pk=pk)
    form_data = request.POST if request.method == "POST" else None
    files = request.FILES if request.method == "POST" else None
    form = config["form"](
        form_data,
        files,
        instance=item,
    )
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, f'{config["singular"].capitalize()} updated.')
        return redirect("dashboard_section", section=section)

    return render(
        request,
        "backend/form.html",
        {
            "form": form,
            "title": f'Edit {config["singular"]}',
            "cancel_url": reverse("dashboard_section", kwargs={"section": section}),
        },
    )


@local_only
def dashboard_delete(request, section, pk):
    config = _section_config(section)
    item = get_object_or_404(config["model"], pk=pk)
    if request.method == "POST":
        item.delete()
        messages.success(request, f'{config["singular"].capitalize()} deleted.')
        return redirect("dashboard_section", section=section)

    return render(
        request,
        "backend/confirm_delete.html",
        {
            "item": item,
            "title": f'Delete {config["singular"]}',
            "cancel_url": reverse("dashboard_section", kwargs={"section": section}),
        },
    )
