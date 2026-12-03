from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactMessageForm
from .models import Project

def home(request):
    return render(request, "pages/home.html")

def about(request):
    return render(request, "pages/about.html")

def projects(request):
    projects = Project.objects.all().order_by("-created_at")
    return render(request, "pages/projects.html", {"projects": projects})

def contact(request):
    if request.method == "POST":
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks for your message. I'll be in touch soon.")
            return redirect("contact")
    else:
        form = ContactMessageForm()

    return render(request, "pages/contact.html", {"form": form})