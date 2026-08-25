from django.contrib import admin
from .models import Project, ProjectDocument, ProjectGalleryImage, ProjectImpact, TeamMember
from django.contrib import admin

admin.site.site_header = "Hannah community development project administration"
admin.site.site_title = "Hannah community development project administration"
admin.site.index_title = "Welcome to Hannah community development project administration"

class ProjectImpactInline(admin.TabularInline):
    model = ProjectImpact
    extra = 1


class ProjectGalleryInline(admin.TabularInline):
    model = ProjectGalleryImage
    extra = 1


class ProjectDocumentInline(admin.TabularInline):
    model = ProjectDocument
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "location", "start_date", "end_date", "is_active")
    list_filter = ("status", "is_active", "location")
    search_fields = ("title", "description", "location", "focus_area", "beneficiaries", "partners")
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ("status", "is_active")
    inlines = [ProjectImpactInline, ProjectGalleryInline, ProjectDocumentInline]


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "position", "location", "email", "display_order", "is_active")
    list_filter = ("is_active", "position", "location")
    search_fields = ("name", "position", "bio", "email", "phone")
    list_editable = ("display_order", "is_active")
