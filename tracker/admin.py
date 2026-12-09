
from django.contrib import admin
from django.db.models import Count
from .models import MoodCategory, MoodEntry, Tag


# MoodCategory
@admin.register(MoodCategory)
class MoodCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "entry_count")
    search_fields = ("name",)

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(
            _entries=Count("entries")
        )

    @admin.display(description="Entries", ordering="_entries")
    def entry_count(self, obj):
        return obj._entries


# Tag
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "entry_count")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(
            _entries=Count("entries")
        )

    @admin.display(description="Entries", ordering="_entries")
    def entry_count(self, obj):
        return obj._entries


# MoodEntry
@admin.register(MoodEntry)
class MoodEntryAdmin(admin.ModelAdmin):
    list_display = (
        "user", "mood", "intensity",
        "category", "short_note", "created_at"
    )
    list_display_links = ("user", "mood")
    list_editable = ("intensity",)
    list_filter = ("mood", "category", "created_at")
    date_hierarchy = "created_at"
    ordering = ("-created_at",)
    list_per_page = 20

    @admin.display(description="Note")
    def short_note(self, obj):
        return obj.note[:40]
