from django.contrib import admin

from .models import ContactMessage, Experience, Project, Service, Skill

admin.site.site_header = "VINITH.DEV dashboard"
admin.site.site_title = "VINITH.DEV admin"
admin.site.index_title = "Manage portfolio content"


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "is_featured", "sort_order", "updated_at")
    list_filter = ("status", "is_featured")
    search_fields = ("title", "summary", "description", "technologies")
    prepopulated_fields = {"slug": ("title",)}
    ordering = ("sort_order", "title")


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "sort_order")
    list_filter = ("is_active",)
    search_fields = ("title", "summary", "description") 
    ordering = ("sort_order", "title")


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "is_featured", "sort_order")
    list_filter = ("category", "is_featured")
    search_fields = ("name", "note")
    ordering = ("sort_order", "name")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("title", "organization", "kind", "period_label", "sort_order")
    list_filter = ("kind",)
    search_fields = ("title", "organization", "description")
    ordering = ("sort_order", "title")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "name", "email", "created_at", "is_read")
    list_editable = ("is_read",)
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
    ordering = ("-created_at",)

    def has_add_permission(self, request):
        return False
