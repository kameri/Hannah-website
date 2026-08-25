from django.shortcuts import get_object_or_404, render

from .models import Project, TeamMember


def home(request):
    projects = Project.objects.filter(is_active=True).exclude(
        status=Project.STATUS_ARCHIVED
    )[:3]
    return render(request, "home.html", {"projects": projects})


def about(request):
    return render(request, "about.html")


def projects(request):
    projects = Project.objects.filter(is_active=True).exclude(
        status=Project.STATUS_ARCHIVED
    )
    completed_projects = projects.filter(status=Project.STATUS_COMPLETED)
    upcoming_projects = projects.filter(
        status__in=[Project.STATUS_PLANNED, Project.STATUS_ONGOING]
    )
    return render(
        request,
        "projects.html",
        {
            "projects": projects,
            "completed_projects": completed_projects,
            "upcoming_projects": upcoming_projects,
        },
    )


def project_detail(request, slug):
    project = get_object_or_404(
        Project.objects.prefetch_related("impacts", "gallery", "documents"),
        slug=slug,
        is_active=True,
    )
    return render(
        request,
        "project_detail.html",
        {
            "project": project,
            "impacts": project.impacts.all(),
            "gallery": project.gallery.all(),
            "documents": project.documents.all(),
        },
    )


def team(request):
    team_members = TeamMember.objects.filter(is_active=True)
    return render(request, "team.html", {"team_members": team_members})
