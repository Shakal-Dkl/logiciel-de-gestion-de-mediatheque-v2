from django.db import models
from datetime import date, timedelta
import logging

# Configuration du logging
logger = logging.getLogger(__name__)

# HÉRITAGE POO - Classe Media parent (requis pour l'évaluation)
class Media(models.Model):
    """Classe mère abstraite pour tous les médias"""
    titre = models.CharField(max_length=200)
    disponible = models.BooleanField(default=True)
    date_ajout = models.DateField(auto_now_add=True)
    
    class Meta:
        abstract = True  # Classe abstraite Django
    
    def __str__(self):
        return self.titre
    
    def emprunter(self):
        """Marquer le média comme emprunté"""
        if self.disponible:
            self.disponible = False
            self.save()
            logger.info(f"Média '{self.titre}' emprunté")
            return True
        return False
    
    def retourner(self):
        """Marquer le média comme disponible"""
        if not self.disponible:
            self.disponible = True
            self.save()
            logger.info(f"Média '{self.titre}' retourné")
            return True
        return False

# HÉRITAGE - Les classes héritent de Media
class Livre(Media):
    """Livre hérite de Media"""
    auteur = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.titre} - {self.auteur}"

class DVD(Media):
    """DVD hérite de Media"""
    realisateur = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.titre} - {self.realisateur}"

class CD(Media):
    """CD hérite de Media"""
    artiste = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.titre} - {self.artiste}"

# NOUVEAU MODÈLE REQUIS
class JeuDePlateau(models.Model):
    """Jeu de plateau - pas d'emprunt, consultation sur place"""
    titre = models.CharField(max_length=200)
    createur = models.CharField(max_length=100)
    date_ajout = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.titre} - {self.createur}"

class Membre(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField()
    date_inscription = models.DateField(auto_now_add=True)
    actif = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.prenom} {self.nom}"
    
    def peut_emprunter(self):
        # Maximum 3 emprunts
        emprunts_actifs = self.emprunt_set.filter(date_retour__isnull=True)
        if emprunts_actifs.count() >= 3:
            return False
        
        # Vérifier les retards
        for emprunt in emprunts_actifs:
            if emprunt.est_en_retard():
                return False
        
        return True

class Emprunt(models.Model):
    membre = models.ForeignKey(Membre, on_delete=models.CASCADE)
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE, null=True, blank=True)
    dvd = models.ForeignKey(DVD, on_delete=models.CASCADE, null=True, blank=True)
    cd = models.ForeignKey(CD, on_delete=models.CASCADE, null=True, blank=True)
    date_emprunt = models.DateField(auto_now_add=True)
    date_retour_prevue = models.DateField()
    date_retour = models.DateField(null=True, blank=True)
    
    def save(self, *args, **kwargs):
        if not self.date_retour_prevue:
            self.date_retour_prevue = date.today() + timedelta(days=7)
        super().save(*args, **kwargs)
    
    def est_en_retard(self):
        if self.date_retour:
            return False
        return date.today() > self.date_retour_prevue
    
    def retourner(self):
        self.date_retour = date.today()
        # Rendre le média disponible
        if self.livre:
            self.livre.disponible = True
            self.livre.save()
        elif self.dvd:
            self.dvd.disponible = True
            self.dvd.save()
        elif self.cd:
            self.cd.disponible = True
            self.cd.save()
        self.save()
    
    def __str__(self):
        media = self.livre or self.dvd or self.cd
        return f"{self.membre} - {media}"