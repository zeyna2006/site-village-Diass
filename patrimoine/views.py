from django.http import Http404
from django.shortcuts import render
from .models import Section

PAGES = {
    "culture": ("Notre culture", "Traditions, danses, musiques et savoir-faire de Diass."),
    "histoire": ("Notre histoire", "De la fondation du village à aujourd'hui."),
    "patrimoine": ("Notre patrimoine", "Les lieux et les trésors que nous transmettons."),
}

def accueil(request):
    return render(request, "accueil.html", {
        "valeurs": Section.objects.filter(categorie="valeurs").order_by("date_ajout"),
        "hospitalite": Section.objects.filter(categorie="hospitalite").order_by("date_ajout"),
    })

def page(request, categorie):
    if categorie not in PAGES:
        raise Http404
    titre, intro = PAGES[categorie]
    return render(request, "page.html", {
        "categorie": categorie,
        "titre": titre,
        "intro": intro,
        "sections": Section.objects.filter(categorie=categorie).order_by("date_ajout"),
    })