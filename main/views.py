from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import redirect, render

from main.models import Note


# Main page
def show_main(request):
    context = {
        "name": "Home"
    }
    return render(request, "index.html", context)


# Note list page
def show_note(request):
    context = {
        "name": "Note List",
        "note_list": Note.objects.all()
    }
    return render(request, "notes.html", context)