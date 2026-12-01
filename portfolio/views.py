from django.conf import settings
from django.contrib import messages
from django.shortcuts import redirect, render
from django.utils import timezone

from .forms import ContactMessageForm
from .models import Experience, Project, Service, Skill


def home(request):
    context = {
        "services": Service.objects.filter(is_active=True)[:3],
        "skills": Skill.objects.filter(is_featured=True)[:6],
        "projects": Project.objects.filter(is_featured=True)[:3],
    }
    return render(request, "portfolio/home.html", context)


def about(request):
    return render(request, "portfolio/about.html")


def services(request):
    return render(
        request,
        "portfolio/services.html",
        {"services": Service.objects.filter(is_active=True)},
    )


def skills(request):
    grouped_skills = []
    for category, label in Skill.Category.choices:
        entries = Skill.objects.filter(category=category, is_featured=True)
        if entries.exists():
            grouped_skills.append({"label": label, "entries": entries})
    return render(request, "portfolio/skills.html", {"grouped_skills": grouped_skills})


def projects(request):
    return render(request, "portfolio/projects.html", {"projects": Project.objects.all()})


def experience(request):
    return render(
        request,
        "portfolio/experience.html",
        {"experiences": Experience.objects.all()},
    )


def contact(request):
    if request.method == "POST":
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            now = timezone.now().timestamp()
            recent = [
                stamp
                for stamp in request.session.get("contact_submissions", [])
                if now - stamp < 600
            ]
            if len(recent) >= 3:
                messages.error(
                    request,
                    "Please wait a few minutes before sending another message.",
                )
            else:
                form.save()
                recent.append(now)
                request.session["contact_submissions"] = recent
                messages.success(request, "Thanks — your message has been received.")
                return redirect("contact")
    else:
        form = ContactMessageForm()

    return render(
        request,
        "portfolio/contact.html",
        {
            "form": form,
            "contact_email": settings.PORTFOLIO_EMAIL,
            "contact_phone": settings.PORTFOLIO_PHONE,
            "contact_location": settings.PORTFOLIO_LOCATION,
        },
    )
