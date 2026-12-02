from django.db import models

class Section(models.Model):
    CATEGORIES = [
        ("valeurs", "Valeurs des villageois"),
        ("hospitalite", "Hospitalité"),
        ("culture", "Culture"),
        ("histoire", "Histoire"),
        ("patrimoine", "Patrimoine"),
    ]
    categorie = models.CharField(max_length=20, choices=CATEGORIES)
    titre = models.CharField(max_length=200)
    texte = models.TextField()
    photo = models.ImageField(upload_to="photos/", blank=True)
    date_ajout = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_categorie_display()} : {self.titre}"
