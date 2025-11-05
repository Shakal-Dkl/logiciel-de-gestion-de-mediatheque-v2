# Tests complets pour l'évaluation
from django.test import TestCase, Client
from django.urls import reverse
from .models import Livre, DVD, CD, JeuDePlateau, Membre, Emprunt
from datetime import date, timedelta

class MediaHeritageTest(TestCase):
    """Tests de l'héritage POO (requis pour évaluation)"""
    
    def test_livre_herite_de_media(self):
        """Test : Livre hérite de Media"""
        livre = Livre.objects.create(titre="Test", auteur="Auteur")
        # Vérifier que les méthodes héritées fonctionnent
        self.assertTrue(livre.disponible)
        self.assertTrue(livre.emprunter())  # Méthode héritée
        self.assertFalse(livre.disponible)
        self.assertTrue(livre.retourner())  # Méthode héritée
        self.assertTrue(livre.disponible)
    
    def test_dvd_herite_de_media(self):
        """Test : DVD hérite de Media"""
        dvd = DVD.objects.create(titre="Test Film", realisateur="Réalisateur")
        self.assertTrue(dvd.emprunter())
        self.assertFalse(dvd.disponible)
    
    def test_cd_herite_de_media(self):
        """Test : CD hérite de Media"""
        cd = CD.objects.create(titre="Test Album", artiste="Artiste")
        self.assertTrue(cd.emprunter())
        self.assertFalse(cd.disponible)

class JeuDePlateauTest(TestCase):
    """Tests pour JeuDePlateau (requis pour évaluation)"""
    
    def test_creation_jeu_de_plateau(self):
        """Test : créer un jeu de plateau"""
        jeu = JeuDePlateau.objects.create(
            titre="Monopoly",
            createur="Charles Darrow"
        )
        self.assertEqual(str(jeu), "Monopoly - Charles Darrow")
        self.assertIsNotNone(jeu.date_ajout)

class MembreTest(TestCase):
    """Tests pour la gestion des membres (requis pour évaluation)"""
    
    def test_creation_membre(self):
        """Test : créer un membre"""
        membre = Membre.objects.create(
            nom="Dupont",
            prenom="Jean", 
            email="jean@test.com"
        )
        self.assertEqual(str(membre), "Jean Dupont")
        self.assertTrue(membre.peut_emprunter())
    
    def test_membre_limite_emprunts(self):
        """Test : membre avec limite d'emprunts"""
        membre = Membre.objects.create(nom="Test", prenom="User", email="test@test.com")
        
        # Créer 3 emprunts (limite)
        for i in range(3):
            livre = Livre.objects.create(titre=f"Livre {i}", auteur="Auteur")
            Emprunt.objects.create(membre=membre, livre=livre)
        
        # Le membre ne peut plus emprunter
        self.assertFalse(membre.peut_emprunter())

class EmpruntTest(TestCase):
    """Tests pour la gestion des emprunts (requis pour évaluation)"""
    
    def test_creation_emprunt_livre(self):
        """Test : créer un emprunt de livre"""
        livre = Livre.objects.create(titre="Test", auteur="Auteur")
        membre = Membre.objects.create(nom="Test", prenom="User", email="test@test.com")
        
        emprunt = Emprunt.objects.create(membre=membre, livre=livre)
        self.assertIsNotNone(emprunt.date_retour_prevue)
        self.assertFalse(emprunt.est_en_retard())
    
    def test_retour_emprunt(self):
        """Test : retourner un emprunt"""
        livre = Livre.objects.create(titre="Test", auteur="Auteur")
        membre = Membre.objects.create(nom="Test", prenom="User", email="test@test.com")
        
        # Emprunter
        livre.emprunter()
        emprunt = Emprunt.objects.create(membre=membre, livre=livre)
        self.assertFalse(livre.disponible)
        
        # Retourner
        emprunt.retourner()
        livre.refresh_from_db()
        self.assertTrue(livre.disponible)
        self.assertIsNotNone(emprunt.date_retour)
    
    def test_emprunt_en_retard(self):
        """Test : emprunt en retard"""
        livre = Livre.objects.create(titre="Test", auteur="Auteur")
        membre = Membre.objects.create(nom="Test", prenom="User", email="test@test.com")
        
        emprunt = Emprunt.objects.create(membre=membre, livre=livre)
        # Forcer une date de retour dans le passé
        emprunt.date_retour_prevue = date.today() - timedelta(days=1)
        emprunt.save()
        
        self.assertTrue(emprunt.est_en_retard())

class VuesTest(TestCase):
    """Tests des vues (requis pour évaluation)"""
    
    def setUp(self):
        self.client = Client()
        self.membre = Membre.objects.create(
            nom="Test",
            prenom="User",
            email="test@test.com"
        )
        self.livre = Livre.objects.create(titre="Test Livre", auteur="Auteur Test")
    
    def test_consultation_medias(self):
        """Test : consultation du catalogue public"""
        response = self.client.get('/consultation/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Livre")
    
    def test_gestion_membres(self):
        """Test : afficher la liste des membres"""
        response = self.client.get('/gestion-membres/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test")  # Le nom du membre
    
    def test_creer_membre_post(self):
        """Test : créer un membre via POST"""
        data = {
            'nom': 'Nouveau',
            'prenom': 'Membre',
            'email': 'nouveau@test.com'
        }
        response = self.client.post('/creer-membre/', data)
        self.assertEqual(response.status_code, 302)  # Redirection
        
        # Vérifier que le membre a été créé
        self.assertTrue(Membre.objects.filter(nom='Nouveau').exists())
    
    def test_modifier_membre(self):
        """Test : modifier un membre"""
        response = self.client.get(f'/modifier-membre/{self.membre.id}/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.membre.nom)
    
    def test_supprimer_membre_sans_emprunt(self):
        """Test : supprimer un membre sans emprunt"""
        membre_id = self.membre.id
        response = self.client.get(f'/supprimer-membre/{membre_id}/')
        self.assertEqual(response.status_code, 302)  # Redirection
        
        # Vérifier que le membre a été supprimé
        self.assertFalse(Membre.objects.filter(id=membre_id).exists())
    
    def test_gestion_emprunts(self):
        """Test : afficher la liste des emprunts"""
        emprunt = Emprunt.objects.create(membre=self.membre, livre=self.livre)
        response = self.client.get('/gestion-emprunts/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.livre.titre)
    
    def test_ajouter_media_get(self):
        """Test : afficher le formulaire d'ajout de média"""
        response = self.client.get('/ajouter-media/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ajouter un média")
    
    def test_ajouter_livre_post(self):
        """Test : ajouter un livre via POST"""
        data = {
            'type_media': 'livre',
            'titre': 'Nouveau Livre',
            'auteur': 'Nouvel Auteur'
        }
        response = self.client.post('/ajouter-media/', data)
        self.assertEqual(response.status_code, 302)  # Redirection
        
        # Vérifier que le livre a été créé
        self.assertTrue(Livre.objects.filter(titre='Nouveau Livre').exists())

class IntegrationTest(TestCase):
    """Tests d'intégration complets (requis pour évaluation)"""
    
    def test_workflow_complet_emprunt(self):
        """Test : workflow complet création membre -> emprunt -> retour"""
        # 1. Créer un membre
        membre = Membre.objects.create(
            nom="Integration",
            prenom="Test",
            email="integration@test.com"
        )
        
        # 2. Créer un livre
        livre = Livre.objects.create(titre="Livre Test", auteur="Auteur Test")
        self.assertTrue(livre.disponible)
        
        # 3. Emprunter le livre
        livre.emprunter()
        emprunt = Emprunt.objects.create(membre=membre, livre=livre)
        self.assertFalse(livre.disponible)
        
        # 4. Vérifier que le membre ne peut plus emprunter si limite atteinte
        self.assertTrue(membre.peut_emprunter())  # Encore possible avec 1 emprunt
        
        # 5. Retourner le livre
        emprunt.retourner()
        livre.refresh_from_db()
        self.assertTrue(livre.disponible)
        self.assertIsNotNone(emprunt.date_retour)