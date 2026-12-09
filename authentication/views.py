
from django.http import HttpResponse
from django.shortcuts import redirect , render
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Avg

from django.contrib.auth.models import User
from .forms import LoginForm, SignUpForm, ProfileForm


# Sign Up
class SignUpView(SuccessMessageMixin, CreateView):
    form_class = SignUpForm
    template_name = "registration/signup.html"
    success_url = reverse_lazy("entry_create")
    success_message = "Welcome! Your account is ready."

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("home")

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response


# Login
class UserLoginView(SuccessMessageMixin, LoginView):
    form_class = LoginForm
    template_name = "registration/login.html"
    redirect_authenticated_user = True
    success_message = "You are now logged in."


# Logout
class UserLogoutView(LogoutView):
    pass


# Profile
class ProfileView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    form_class = ProfileForm
    template_name = "accounts/profile.html"
    success_url = reverse_lazy("profile")
    success_message = "Profile updated."

    def get_object(self, queryset=None):
        return User.objects.get(pk=self.request.user.pk)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        entries = self.request.user.entries
        average = entries.aggregate(avg=Avg("intensity"))["avg"]
        context["entry_count"] = entries.count()
        context["average_mood"] = round(average, 1) if average else None
        return context


# Delete Profile
class AccountDeleteView(LoginRequiredMixin, DeleteView):
    template_name = "accounts/account_confirm_delete.html"
    success_url = reverse_lazy("login")

    def get_object(self, queryset=None):
        return self.request.user

    def form_valid(self, form):
        user = self.request.user
        logout(self.request)
        user.delete()
        messages.info(self.request, "Your account has been deleted.")
        return redirect(self.success_url)
