from django.urls import path
from . import views

urlpatterns = [
    path("", views.accueil, name="accueil"),
    path("<slug:categorie>/", views.page, name="page"),
]