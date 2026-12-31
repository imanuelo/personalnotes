from django.urls import path

from main.views import show_main, show_note

app_name = "main"

urlpatterns = [
    path("", show_main, name="show_main"),
    path("note/", show_note, name="show_note"),
]