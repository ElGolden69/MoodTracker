
from django.http import HttpResponse
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render
)
from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import CreateView, UpdateView

from .forms import MoodEntryForm, TagForm
from .models import MoodEntry, Tag


def home(request):
    return render(request, "home.html")


@login_required
def entry_list(request):
    entries = (
        MoodEntry.objects.filter(user=request.user)
        .select_related("category")
        .prefetch_related("tags")
        .order_by("-created_at")
    )

    return render(
        request,
        "moods/entry_list.html",
        {"entries": entries}
    )


class EntryCreateView(
    LoginRequiredMixin,
    SuccessMessageMixin,
    CreateView
):
    model = MoodEntry
    form_class = MoodEntryForm
    template_name = "moods/entry_form.html"
    success_url = reverse_lazy("entry_list")
    success_message = "Mood saved."

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


def entry_detail(request, id):
    return HttpResponse(f"Detail of entry #{id}")


class EntryUpdateView(
    LoginRequiredMixin,
    SuccessMessageMixin,
    UpdateView
):
    form_class = MoodEntryForm
    template_name = "moods/entry_form.html"
    pk_url_kwarg = "id"
    success_url = reverse_lazy("entry_list")
    success_message = "Entry updated."

    def get_queryset(self):
        return MoodEntry.objects.filter(
            user=self.request.user
        )


class TagPageMixin(LoginRequiredMixin, SuccessMessageMixin):
    form_class = TagForm
    template_name = "tags/tag_list.html"
    success_url = reverse_lazy("tag_list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["tags"] = Tag.objects.all()
        return context


class TagListView(TagPageMixin, CreateView):
    model = Tag
    success_message = "Tag created."


class TagUpdateView(TagPageMixin, UpdateView):
    model = Tag
    success_message = "Tag updated."

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["editing"] = self.object
        return context


def entry_delete(request, id):
    return HttpResponse(f"confirm deletion of entry #{id}")


def tag_detail(request, slug):
    return HttpResponse(f"Entries tagged #{slug}")


def category_list(request):
    return HttpResponse("List of mood categories")


@login_required
def stats(request):
    total_entries = 3
    average_mood = 3.6
    average_intensity = 6
    current_streak = 12

    return render(
        request,
        "moods/stats.html",
        {
            "total_entries": total_entries,
            "average_mood": average_mood,
            "average_intensity": average_intensity,
            "current_streak": current_streak
        }
    )
