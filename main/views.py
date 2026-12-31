from django.shortcuts import render

from main.models import Note


def show_main(request):
    context = {
        "name": "Home"
    }
    return render(request, "index.html", context)


def show_note(request):
    context = {
        "name": "Note List",
        "note_list": Note.objects.all()
    }
    return render(request, "notes.html", context)