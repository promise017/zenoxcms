from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline, StackedInline

from .models import FAQ, Audience, Course, Module, Outcome, Plan, Skill


class PlanInline(TabularInline):
    model = Plan
    extra = 1


class ModuleInline(StackedInline):
    model = Module
    extra = 1


class SkillInline(TabularInline):
    model = Skill
    extra = 1


class AudienceInline(StackedInline):
    model = Audience
    extra = 1


class OutcomeInline(StackedInline):
    model = Outcome
    extra = 1


class FAQInline(StackedInline):
    model = FAQ
    extra = 1


@admin.register(Course)
class CourseAdmin(ModelAdmin):
    list_display = [
        "title",
        "program",
        "start_date",
        "price",
        "discount_percent",
        "featured",
        "published",
    ]

    list_filter = ["program", "published", "featured"]
    search_fields = ["title"]
    prepopulated_fields = {"slug": ("title",)}

    inlines = [
        PlanInline,
        ModuleInline,
        SkillInline,
        AudienceInline,
        OutcomeInline,
        FAQInline,
    ]

    fieldsets = (
        ("Basics", {
            "fields": (
                "title", "slug", "kicker", "tagline",
                "description", "long_description",
                "image", "program",
            )
        }),
        ("Quick facts", {
            "fields": (
                "duration", "module_count", "schedule",
                "level", "mode", "batch_size",
                "start_date", "prerequisites", "credential",
            )
        }),
        ("Card price and labels", {
            "fields": (
                "price", "discount_percent",
                "badge", "scholarship_note",
            )
        }),
        ("Visibility", {
            "fields": ("featured", "published")
        }),
    )