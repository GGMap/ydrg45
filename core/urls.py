from django.urls import path
from .views import form_view, save_form, list_view

urlpatterns = [
    path("", form_view, name="form"),
    path("save/", save_form, name="save"),
    path("list/", list_view, name="list"),
]
