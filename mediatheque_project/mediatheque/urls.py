from django.urls import path
from . import views

# URLs complètes pour l'évaluation
urlpatterns = [
    # Interface publique
    path('', views.accueil_public, name='accueil'),
    path('consultation/', views.consultation_medias, name='catalogue'),
    
    # Dashboard administrateur
    path('dashboard/', views.dashboard_simple, name='dashboard'),
    
    # Gestion des membres (requis pour évaluation)
    path('gestion-membres/', views.gestion_membres, name='gestion_membres'),
    path('creer-membre/', views.creer_membre, name='creer_membre'),
    path('modifier-membre/<int:membre_id>/', views.modifier_membre, name='modifier_membre'),
    path('supprimer-membre/<int:membre_id>/', views.supprimer_membre, name='supprimer_membre'),
    
    # Gestion des emprunts (requis pour évaluation)
    path('gestion-emprunts/', views.gestion_emprunts, name='gestion_emprunts'),
    path('creer-emprunt/', views.creer_emprunt, name='creer_emprunt'),
    path('retourner-emprunt/<int:emprunt_id>/', views.retourner_emprunt, name='retourner_emprunt'),
    
    # Gestion des médias (requis pour évaluation)
    path('ajouter-media/', views.ajouter_media, name='ajouter_media'),
    
    # Données de test
    path('creer-test/', views.creer_donnees_test, name='creer_test'),
]