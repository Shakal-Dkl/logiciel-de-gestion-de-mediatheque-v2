# 📚 Médiathèque - Application Django

Une application web de gestion de médiathèque développée avec Django, permettant de gérer des livres, DVDs, CDs, jeux de plateau et les emprunts des membres.

## 🎯 Fonctionnalités

- **Gestion des médias** : Livres, DVDs, CDs et jeux de plateau
- **Gestion des membres** : Inscription, blocage, historique des emprunts
- **Système d'emprunts** : Gestion des prêts avec dates de retour et pénalités
- **Interface publique** : Catalogue consultable par tous
- **Interface d'administration** : Tableau de bord pour les bibliothécaires
- **Statistiques** : Vue d'ensemble des collections et emprunts

## 🛠️ Installation

### Prérequis

- Python 3.8+ installé sur votre système
- Git (optionnel, pour cloner le projet)

### Étapes d'installation

1. **Cloner ou télécharger le projet**
   ```bash
   git clone <url-du-projet>
   cd mediatheque_project
   ```

2. **Créer un environnement virtuel**
   ```bash
   python -m venv .venv
   ```

3. **Activer l'environnement virtuel**
   
   **Sur Windows (PowerShell) :**
   ```powershell
   .venv\Scripts\Activate.ps1
   ```
   
   **Sur Windows (Command Prompt) :**
   ```cmd
   .venv\Scripts\activate.bat
   ```
   
   **Sur Linux/Mac :**
   ```bash
   source .venv/bin/activate
   ```

4. **Installer Django**
   ```bash
   pip install django
   ```

5. **Appliquer les migrations de base de données**
   ```bash
   python manage.py migrate
   ```

6. **Créer des données d'exemple (optionnel)**
   ```bash
   # Via l'interface web après démarrage du serveur
   http://127.0.0.1:8000/creer-test/
   ```

## 👨‍💼 Création d'un administrateur

Pour accéder à l'interface d'administration complète de Django, vous devez créer un compte superutilisateur.

### Méthode 1 : Création interactive (recommandée)

1. **Lancer la commande de création**
   ```bash
   python manage.py createsuperuser
   ```

2. **Suivre les instructions à l'écran** :
   ```
   Nom d'utilisateur (leave blank to use 'votre_nom'): admin
   Adresse électronique: admin@mediatheque.com
   Password: ********
   Password (again): ********
   Superuser created successfully.
   ```

   **Important** :
   - **Nom d'utilisateur** : Choisissez un nom simple (ex: `admin`, `bibliothecaire`)
   **Email** : Peut être fictif pour les tests (ex: `admin@mediatheque.com`)
   
   > **💡 Note** : L'interface d'administration est entièrement en français !
   - **Mot de passe** : Minimum 8 caractères, pas trop simple


```

### Connexion à l'interface d'administration

1. **Démarrer le serveur**
   ```bash
   python manage.py runserver
   ```

2. **Aller sur l'interface d'administration**
   - URL : `http://127.0.0.1:8000/admin/`

3. **Se connecter avec vos identifiants**
   - Nom d'utilisateur : `admin` (ou celui choisi)
   - Mot de passe : admin123

### Que pouvez-vous faire en tant qu'administrateur ?

- ✅ **Gérer tous les médias** : Ajouter, modifier, supprimer des livres, DVDs, CDs, jeux
- ✅ **Gérer les membres** : Créer des comptes, bloquer/débloquer des utilisateurs
- ✅ **Gérer les emprunts** : Voir tous les emprunts, forcer des retours
- ✅ **Voir les statistiques** complètes
- ✅ **Configurer l'application** : Permissions, groupes d'utilisateurs
- ✅ **Importer/Exporter des données** en masse

### Sécurité - Bonnes pratiques

🔐 **Recommandations importantes** :
- **Mot de passe fort** : Minimum 12 caractères avec chiffres et symboles
- **Nom d'utilisateur unique** : Évitez "admin" en production
- **Email valide** : Pour recevoir les notifications système
- **Sauvegarde régulière** : De la base de données (fichier `db.sqlite3`)

### Créer des utilisateurs supplémentaires

1. **Via l'interface d'administration** :
   - Allez sur `http://127.0.0.1:8000/admin/auth/user/`
   - Cliquez "Ajouter un utilisateur"
   - Définissez les permissions appropriées

2. **Via le terminal** :
   ```bash
   python manage.py shell
   >>> from django.contrib.auth.models import User
   >>> User.objects.create_user('bibliothecaire2', 'biblio@mediatheque.com', 'motdepasse')
   ```

### Récupérer un mot de passe oublié

Si vous oubliez le mot de passe administrateur :

```bash
python manage.py shell
>>> from django.contrib.auth.models import User
>>> user = User.objects.get(username='admin')
>>> user.set_password('nouveau_motdepasse')
>>> user.save()
>>> exit()
```

### 🎯 Guide détaillé de l'interface d'administration

Une fois connecté sur `http://127.0.0.1:8000/admin/`, vous aurez accès à :

#### 📚 **Section MEDIATHEQUE**
- **Livres** : Gérer tous les livres de la collection
  - Ajouter de nouveaux livres (titre, auteur)
  - Modifier la disponibilité
  - Rechercher par titre ou auteur
  - Filtrer par disponibilité et date d'ajout

- **DVDs** : Gestion des films
  - Ajouter des DVDs (titre, réalisateur)
  - Même fonctionnalités que les livres

- **CDs** : Collection musicale
  - Ajouter des CDs (titre, artiste)
  - Gestion de la disponibilité

- **Jeux de plateau** : Ludothèque
  - Ajouter des jeux (titre, créateur)
  - Pas de système d'emprunt (consultation sur place)

- **Membres** : Gestion des utilisateurs
  - **Actions spéciales** :
    - Bloquer/débloquer des membres en masse
    - Voir le nombre d'emprunts actifs
    - Rechercher par nom
  - Voir l'historique d'inscription

- **Emprunts** : Suivi des prêts
  - **Colonnes affichées** :
    - Membre emprunteur
    - Média emprunté (avec type)
    - Dates d'emprunt et retour prévu
    - Statut de retard
  - **Actions spéciales** :
    - Marquer comme rendu en masse
    - Filtrer par dates et statuts

#### 🔧 **Section AUTHENTICATION AND AUTHORIZATION**
- **Users** : Gestion des comptes administrateurs
- **Groups** : Création de groupes de permissions

### 📋 **Workflow typique d'administration**

1. **Ajout de nouveaux médias** :
   ```
   Interface Bibliothécaire → Médiathèque → Livres → Ajouter
   - Remplir : Nom, Auteur
   - Le système gère automatiquement : type_media, disponible, date_ajout
   ```

2. **Gestion d'un emprunt** :
   ```
   Interface Bibliothécaire → Médiathèque → Emprunts → Voir tous
   - Filtrer par membre ou date
   - Actions : Marquer comme rendu si nécessaire
   ```

3. **Blocage d'un membre** :
   ```
   Interface Bibliothécaire → Médiathèque → Membres
   - Sélectionner le(s) membre(s)
   - Action : "Bloquer les membres sélectionnés"
   ```


## 🚀 Lancement de l'application

1. **Activer l'environnement virtuel** (si pas déjà fait)
   ```powershell
   .venv\Scripts\Activate.ps1
   ```

2. **Lancer le serveur de développement**
   ```bash
   python manage.py runserver
   ```

3. **Ouvrir l'application dans le navigateur**
   - Accédez à : `http://127.0.0.1:8000/`

4. **Pour arrêter le serveur**
   - Appuyez sur `Ctrl + C` dans le terminal

## 🎮 Utilisation de l'application

### 🌐 Interface publique (Membres)

**URL** : `http://127.0.0.1:8000/`

Cette interface permet aux visiteurs de :
- **Consulter le catalogue** : Voir tous les médias disponibles
- **Rechercher des médias** : Par titre, auteur, réalisateur, etc.
- **Voir la disponibilité** : Savoir si un média est disponible à l'emprunt

**Navigation** :
- Cliquez sur "Accueil" pour revenir au catalogue public
- Les médias sont organisés par catégories (Livres, DVDs, CDs, Jeux)

### 👨‍💼 Interface d'administration (Bibliothécaires)

L'application propose **deux interfaces d'administration** :

#### 🎨 **Interface personnalisée** (Recommandée pour les bibliothécaires)
Interface simple et intuitive, spécialement conçue pour les bibliothécaires.

#### 🔧 **Interface Bibliothécaire** (Pour les super-administrateurs)
**URL** : `http://127.0.0.1:8000/admin/`
Interface technique complète de Django avec toutes les fonctionnalités avancées.

#### Tableau de bord
**URL** : `http://127.0.0.1:8000/dashboard/`
- **Statistiques en temps réel** : Nombre de médias, membres, emprunts
- **Vue d'ensemble** : État général de la médiathèque
- **Actions rapides** : Liens vers les sections principales

#### Gestion des membres
**URL** : `http://127.0.0.1:8000/gestion-membres/`

Fonctionnalités :
- ✅ **Créer un nouveau membre** : `/creer-membre/`
- ✅ **Voir tous les membres** inscrits
- ✅ **Modifier un membre** : `/modifier-membre/<id>/`
- ✅ **Supprimer un membre** : `/supprimer-membre/<id>/`
- ✅ **Statut des membres** : Actif ou Bloqué

#### Gestion des emprunts
**URL** : `http://127.0.0.1:8000/gestion-emprunts/`

Fonctionnalités :
- ✅ **Créer un emprunt** : `/creer-emprunt/`
- ✅ **Voir tous les emprunts** en cours et terminés
- ✅ **Retourner un emprunt** : `/retourner-emprunt/<id>/`
- ✅ **Gestion des retards** automatique

#### Gestion des médias
**URL** : `http://127.0.0.1:8000/consultation/`

Fonctionnalités :
- ✅ **Inventaire complet** : Tous les livres, DVDs, CDs et jeux de plateau
- ✅ **Ajouter un média** : `/ajouter-media/` (tous types)
- ✅ **Statut de disponibilité** : Disponible ou emprunté
- ✅ **Héritage POO** : Classe Media parent
- ✅ **Informations détaillées** : Auteur, réalisateur, artiste, créateur

### 🔧 Administration Bibliothécaire (Super-admin)

**URL** : `http://127.0.0.1:8000/admin/` (nécessite un superutilisateur)

Si vous avez créé un superutilisateur, vous pouvez :
- **Gérer les utilisateurs** du système
- **Ajouter/modifier/supprimer** des médias
- **Gérer les membres** et leurs statuts
- **Consulter les emprunts** en cours
- **Configuration avancée** de l'application

## 📊 Structure des données

### Médias
- **Livres** : Titre, Auteur, Disponibilité
- **DVDs** : Titre, Réalisateur, Disponibilité  
- **CDs** : Titre, Artiste, Disponibilité
- **Jeux de plateau** : Titre, Créateur

### Membres
- **Informations** : Nom, Date d'inscription
- **Statut** : Actif ou Bloqué
- **Règles** : Maximum 3 emprunts simultanés

### Emprunts
- **Durée** : 1 semaine par défaut
- **Gestion des retards** : Blocage automatique
- **Historique** : Suivi complet des prêts



### 🇫🇷 Interface entièrement en français

L'application est configurée pour fonctionner entièrement en français :

- **Langue** : `fr-fr` (français de France)
- **Fuseau horaire** : `Europe/Paris`
- **Interface d'administration** : Labels, messages et actions en français
- **Formats de date** : Format français (JJ/MM/AAAA)
- **Noms des modèles** : 
  - Livre → Livres
  - DVD → DVDs
  - CD → CDs
  - Jeu de plateau → Jeux de plateau
  - Membre → Membres
  - Emprunt → Emprunts

**Configuration dans `settings.py`** :
```python
LANGUAGE_CODE = 'fr-fr'
TIME_ZONE = 'Europe/Paris'
```

### Ajouter des données

1. **Via l'interface d'administration Bibliothécaire**
   - Créez un superutilisateur : `python manage.py createsuperuser`
   - Connectez-vous à `http://127.0.0.1:8000/admin/`

2. **Via l'interface de test**
   - Démarrez le serveur : `python manage.py runserver`
   - Allez sur : `http://127.0.0.1:8000/creer-test/`

### Commandes utiles

```bash
# Créer de nouvelles migrations après modification des modèles
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Créer un superutilisateur
python manage.py createsuperuser

# Collecter les fichiers statiques (pour la production)
python manage.py collectstatic

# Lancer les tests
python manage.py test
```

## 🚨 Résolution de problèmes

### Le serveur ne démarre pas
1. Vérifiez que l'environnement virtuel est activé
2. Vérifiez que Django est installé : `pip list | grep Django`
3. Vérifiez que vous êtes dans le bon répertoire

### Erreur de template
1. Vérifiez que les dossiers `templates/` existent
2. Redémarrez le serveur : `Ctrl + C` puis `python manage.py runserver`

### Base de données corrompue
1. Supprimez le fichier `db.sqlite3`
2. Réexécutez : `python manage.py migrate`
3. Recréez les données : `python create_sample_data.py`

## 📧 Support

Pour toute question ou problème :
1. Vérifiez cette documentation
2. Consultez les logs du serveur dans le terminal
3. Vérifiez la configuration dans `settings.py`


**Version** : 1.0  
**Framework** : Django 5.2.7  
**Python** : 3.8+  
**Base de données** : SQLite (par défaut)