from django.contrib import admin
from .models import Livre, DVD, CD, JeuDePlateau, Membre, Emprunt

# Administration Django complète

@admin.register(Livre)
class LivreAdmin(admin.ModelAdmin):
    list_display = ['titre', 'auteur', 'disponible']
    list_filter = ['disponible']
    search_fields = ['titre', 'auteur']

@admin.register(DVD)
class DVDAdmin(admin.ModelAdmin):
    list_display = ['titre', 'realisateur', 'disponible']
    list_filter = ['disponible']
    search_fields = ['titre', 'realisateur']

@admin.register(CD)
class CDAdmin(admin.ModelAdmin):
    list_display = ['titre', 'artiste', 'disponible']
    list_filter = ['disponible']
    search_fields = ['titre', 'artiste']

@admin.register(JeuDePlateau)
class JeuDePlateauAdmin(admin.ModelAdmin):
    list_display = ['titre', 'createur', 'date_ajout']
    search_fields = ['titre', 'createur']
    list_filter = ['date_ajout']

@admin.register(Membre)
class MembreAdmin(admin.ModelAdmin):
    list_display = ['nom', 'prenom', 'email', 'actif']
    list_filter = ['actif']
    search_fields = ['nom', 'prenom', 'email']

@admin.register(Emprunt)
class EmpruntAdmin(admin.ModelAdmin):
    list_display = ['membre', 'get_media', 'date_emprunt', 'date_retour_prevue', 'date_retour']
    list_filter = ['date_emprunt', 'date_retour']
    
    def get_media(self, obj):
        """Affiche le média emprunté"""
        return obj.livre or obj.dvd or obj.cd
    get_media.short_description = 'Média'