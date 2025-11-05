from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from django.db import transaction
from .models import Livre, DVD, CD, JeuDePlateau, Membre, Emprunt
import logging
from datetime import date, timedelta

logger = logging.getLogger(__name__)

# VUES PRINCIPALES DE L'APPLICATION
def accueil_public(request):
    """Page d'accueil simple avec du HTML basique"""
    livres = Livre.objects.all()
    dvds = DVD.objects.all()
    cds = CD.objects.all()
    
    html = """
    <html>
    <head><title>Médiathèque</title></head>
    <body style='font-family: Arial; padding: 20px;'>
        <h1>🏛️ Bienvenue à la Médiathèque</h1>
        <p><a href='/consultation/'>📖 Voir le catalogue complet</a> | 
           <a href='/admin/'>👨‍💼 Administration</a></p>
        
        <h2>📊 Statistiques</h2>
        <ul>
            <li>📚 Livres : {nb_livres}</li>
            <li>🎬 DVDs : {nb_dvds}</li>
            <li>🎵 CDs : {nb_cds}</li>
            <li>👥 Membres : {nb_membres}</li>
        </ul>
        
        <h2>📚 Derniers livres ajoutés</h2>
        <ul>
    """.format(
        nb_livres=livres.count(),
        nb_dvds=dvds.count(), 
        nb_cds=cds.count(),
        nb_membres=Membre.objects.count()
    )
    
    for livre in livres[:5]:
        statut = "✅ Disponible" if livre.disponible else "❌ Emprunté"
        html += f"<li><strong>{livre.titre}</strong> par {livre.auteur} - {statut}</li>"
    
    html += """
        </ul>
        <p><a href='/consultation/'>➡️ Voir tout le catalogue</a></p>
    </body>
    </html>
    """
    return HttpResponse(html)

def consultation_medias(request):
    """Liste tous les médias - HTML simple"""
    livres = Livre.objects.all()
    dvds = DVD.objects.all()
    cds = CD.objects.all()
    
    html = """
    <html>
    <head><title>Catalogue - Médiathèque</title></head>
    <body style='font-family: Arial; padding: 20px;'>
        <h1>📖 Catalogue de la médiathèque</h1>
        <p><a href='/'>🏠 Retour accueil</a> | <a href='/admin/'>👨‍💼 Administration</a></p>
        
        <h2>📚 Livres ({nb_livres})</h2>
        <table border='1' style='width:100%; border-collapse: collapse;'>
            <tr style='background-color: #f0f0f0;'>
                <th style='padding: 8px;'>Titre</th>
                <th style='padding: 8px;'>Auteur</th>
                <th style='padding: 8px;'>Statut</th>
            </tr>
    """.format(nb_livres=livres.count())
    
    for livre in livres:
        statut = "✅ Disponible" if livre.disponible else "❌ Emprunté"
        html += f"""
            <tr>
                <td style='padding: 8px;'>{livre.titre}</td>
                <td style='padding: 8px;'>{livre.auteur}</td>
                <td style='padding: 8px;'>{statut}</td>
            </tr>"""
    
    html += f"""
        </table>
        
        <h2>🎬 DVDs ({dvds.count()})</h2>
        <table border='1' style='width:100%; border-collapse: collapse;'>
            <tr style='background-color: #f0f0f0;'>
                <th style='padding: 8px;'>Titre</th>
                <th style='padding: 8px;'>Réalisateur</th>
                <th style='padding: 8px;'>Statut</th>
            </tr>
    """
    
    for dvd in dvds:
        statut = "✅ Disponible" if dvd.disponible else "❌ Emprunté"
        html += f"""
            <tr>
                <td style='padding: 8px;'>{dvd.titre}</td>
                <td style='padding: 8px;'>{dvd.realisateur}</td>
                <td style='padding: 8px;'>{statut}</td>
            </tr>"""
    
    html += f"""
        </table>
        
        <h2>🎵 CDs ({cds.count()})</h2>
        <table border='1' style='width:100%; border-collapse: collapse;'>
            <tr style='background-color: #f0f0f0;'>
                <th style='padding: 8px;'>Titre</th>
                <th style='padding: 8px;'>Artiste</th>
                <th style='padding: 8px;'>Statut</th>
            </tr>
    """
    
    for cd in cds:
        statut = "✅ Disponible" if cd.disponible else "❌ Emprunté"
        html += f"""
            <tr>
                <td style='padding: 8px;'>{cd.titre}</td>
                <td style='padding: 8px;'>{cd.artiste}</td>
                <td style='padding: 8px;'>{statut}</td>
            </tr>"""
    
    html += """
        </table>
    </body>
    </html>
    """
    return HttpResponse(html)

def dashboard_simple(request):
    """Tableau de bord simple pour les bibliothécaires"""
    membres = Membre.objects.all()
    emprunts = Emprunt.objects.filter(date_retour__isnull=True)
    
    html = """
    <html>
    <head><title>Dashboard - Médiathèque</title></head>
    <body style='font-family: Arial; padding: 20px;'>
        <h1>👨‍💼 Tableau de bord Bibliothécaire</h1>
        <p><a href='/'>🏠 Accueil</a> | <a href='/admin/'>🔧 Django Admin complet</a></p>
        
        <h2>📊 Résumé</h2>
        <ul>
            <li>📚 Livres : {nb_livres}</li>
            <li>🎬 DVDs : {nb_dvds}</li>
            <li>🎵 CDs : {nb_cds}</li>
            <li>👥 Membres : {nb_membres}</li>
            <li>📋 Emprunts en cours : {nb_emprunts}</li>
        </ul>
        
        <h2>👥 Membres inscrits</h2>
        <table border='1' style='width:100%; border-collapse: collapse;'>
            <tr style='background-color: #f0f0f0;'>
                <th style='padding: 8px;'>Nom</th>
                <th style='padding: 8px;'>Email</th>
                <th style='padding: 8px;'>Peut emprunter?</th>
            </tr>
    """.format(
        nb_livres=Livre.objects.count(),
        nb_dvds=DVD.objects.count(),
        nb_cds=CD.objects.count(),
        nb_membres=membres.count(),
        nb_emprunts=emprunts.count()
    )
    
    for membre in membres:
        peut_emprunter = "✅ Oui" if membre.peut_emprunter() else "❌ Non"
        html += f"""
            <tr>
                <td style='padding: 8px;'>{membre}</td>
                <td style='padding: 8px;'>{membre.email}</td>
                <td style='padding: 8px;'>{peut_emprunter}</td>
            </tr>"""
    
    html += """
        </table>
        
        <h2>📋 Emprunts en cours</h2>
        <table border='1' style='width:100%; border-collapse: collapse;'>
            <tr style='background-color: #f0f0f0;'>
                <th style='padding: 8px;'>Membre</th>
                <th style='padding: 8px;'>Média</th>
                <th style='padding: 8px;'>Date retour prévue</th>
                <th style='padding: 8px;'>Statut</th>
            </tr>
    """
    
    for emprunt in emprunts:
        statut = "⚠️ En retard" if emprunt.est_en_retard() else "✅ Dans les temps"
        media = emprunt.livre or emprunt.dvd or emprunt.cd
        html += f"""
            <tr>
                <td style='padding: 8px;'>{emprunt.membre}</td>
                <td style='padding: 8px;'>{media}</td>
                <td style='padding: 8px;'>{emprunt.date_retour_prevue}</td>
                <td style='padding: 8px;'>{statut}</td>
            </tr>"""
    
    html += """
        </table>
        
        <h2>🛠️ Gestion complète</h2>
        <div style='display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin: 20px 0;'>
            <div style='border: 1px solid #ddd; padding: 15px; border-radius: 5px;'>
                <h3>👥 Gestion des Membres</h3>
                <ul>
                    <li><a href='/gestion-membres/'>📋 Voir tous les membres</a></li>
                    <li><a href='/creer-membre/'>➕ Créer un nouveau membre</a></li>
                </ul>
            </div>
            <div style='border: 1px solid #ddd; padding: 15px; border-radius: 5px;'>
                <h3>📚 Gestion des Emprunts</h3>
                <ul>
                    <li><a href='/gestion-emprunts/'>📋 Voir tous les emprunts</a></li>
                    <li><a href='/creer-emprunt/'>➕ Créer un nouvel emprunt</a></li>
                </ul>
            </div>
            <div style='border: 1px solid #ddd; padding: 15px; border-radius: 5px;'>
                <h3>📖 Gestion des Médias</h3>
                <ul>
                    <li><a href='/consultation/'>📋 Voir le catalogue</a></li>
                    <li><a href='/ajouter-media/'>➕ Ajouter un média</a></li>
                </ul>
            </div>
            <div style='border: 1px solid #ddd; padding: 15px; border-radius: 5px;'>
                <h3>⚙️ Administration</h3>
                <ul>
                    <li><a href='/admin/'>🔧 Django Admin complet</a></li>
                    <li><a href='/creer-test/'>🎯 Créer données de test</a></li>
                </ul>
            </div>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)

# Fonction simple pour créer des données de test
@csrf_exempt
def creer_donnees_test(request):
    """Créer des données de test simples"""
    if request.method == 'POST':
        # Créer quelques livres
        Livre.objects.get_or_create(titre="Le Petit Prince", auteur="Saint-Exupéry")
        Livre.objects.get_or_create(titre="1984", auteur="George Orwell")
        
        # Créer quelques DVDs
        DVD.objects.get_or_create(titre="Inception", realisateur="Christopher Nolan")
        
        # Créer quelques CDs
        CD.objects.get_or_create(titre="Abbey Road", artiste="The Beatles")
        
        # Créer un membre
        Membre.objects.get_or_create(
            nom="Dupont", 
            prenom="Jean",
            email="jean.dupont@email.com"
        )
        
        return HttpResponse("""
        <html>
        <body style='font-family: Arial; padding: 20px;'>
            <h1>✅ Données créées avec succès!</h1>
            <p><a href='/'>🏠 Retour accueil</a></p>
        </body>
        </html>
        """)
    
    return HttpResponse("""
    <html>
    <body style='font-family: Arial; padding: 20px;'>
        <h1>🎯 Créer des données de test</h1>
        <p>Cliquez pour créer automatiquement quelques livres, DVDs, CDs et membres de test.</p>
        <form method='post'>
            <button type='submit' style='padding: 10px 20px; font-size: 16px;'>
                ✅ Créer les données de test
            </button>
        </form>
        <p><a href='/'>🏠 Retour accueil</a></p>
    </body>
    </html>
    """)

# ===============================
# NOUVELLES VUES POUR L'ÉVALUATION
# ===============================

@csrf_exempt
def creer_membre(request):
    """Créer un nouveau membre (requis pour évaluation)"""
    if request.method == 'POST':
        nom = request.POST.get('nom', '')
        prenom = request.POST.get('prenom', '')
        email = request.POST.get('email', '')
        
        if nom and prenom and email:
            membre = Membre.objects.create(
                nom=nom,
                prenom=prenom,
                email=email
            )
            logger.info(f"Nouveau membre créé: {membre}")
            return redirect('gestion_membres')
    
    return HttpResponse("""
    <html>
    <body style='font-family: Arial; padding: 20px;'>
        <h1>👤 Créer un nouveau membre</h1>
        <form method='post'>
            <p><label>Nom: <input type='text' name='nom' required></label></p>
            <p><label>Prénom: <input type='text' name='prenom' required></label></p>
            <p><label>Email: <input type='email' name='email' required></label></p>
            <p><button type='submit'>✅ Créer le membre</button></p>
        </form>
        <p><a href='/gestion-membres/'>🔙 Retour liste membres</a></p>
    </body>
    </html>
    """)

def gestion_membres(request):
    """Afficher et gérer tous les membres (requis pour évaluation)"""
    membres = Membre.objects.all().order_by('nom')
    
    html_membres = ""
    for membre in membres:
        emprunts_actifs = membre.emprunt_set.filter(date_retour__isnull=True).count()
        statut_color = "green" if membre.actif else "red"
        
        html_membres += f"""
        <tr>
            <td>{membre.nom}</td>
            <td>{membre.prenom}</td>
            <td>{membre.email}</td>
            <td style='color: {statut_color}'>{'✅ Actif' if membre.actif else '❌ Bloqué'}</td>
            <td>{emprunts_actifs}</td>
            <td>{membre.date_inscription}</td>
            <td>
                <a href='/modifier-membre/{membre.id}/'>✏️ Modifier</a> |
                <a href='/supprimer-membre/{membre.id}/' onclick='return confirm("Supprimer ce membre?")'>❌ Supprimer</a>
            </td>
        </tr>
        """
    
    return HttpResponse(f"""
    <html>
    <body style='font-family: Arial; padding: 20px;'>
        <h1>👥 Gestion des Membres</h1>
        <p><a href='/creer-membre/'>➕ Créer un nouveau membre</a></p>
        
        <table border='1' style='border-collapse: collapse; width: 100%;'>
            <tr style='background: #f0f0f0;'>
                <th>Nom</th><th>Prénom</th><th>Email</th><th>Statut</th><th>Emprunts</th><th>Inscription</th><th>Actions</th>
            </tr>
            {html_membres}
        </table>
        
        <p><a href='/dashboard/'>🏠 Retour dashboard</a></p>
    </body>
    </html>
    """)

@csrf_exempt
def modifier_membre(request, membre_id):
    """Modifier un membre (requis pour évaluation)"""
    membre = get_object_or_404(Membre, id=membre_id)
    
    if request.method == 'POST':
        membre.nom = request.POST.get('nom', membre.nom)
        membre.prenom = request.POST.get('prenom', membre.prenom)
        membre.email = request.POST.get('email', membre.email)
        membre.actif = request.POST.get('actif') == 'on'
        membre.save()
        logger.info(f"Membre modifié: {membre}")
        return redirect('gestion_membres')
    
    checked = "checked" if membre.actif else ""
    
    return HttpResponse(f"""
    <html>
    <body style='font-family: Arial; padding: 20px;'>
        <h1>✏️ Modifier le membre</h1>
        <form method='post'>
            <p><label>Nom: <input type='text' name='nom' value='{membre.nom}' required></label></p>
            <p><label>Prénom: <input type='text' name='prenom' value='{membre.prenom}' required></label></p>
            <p><label>Email: <input type='email' name='email' value='{membre.email}' required></label></p>
            <p><label><input type='checkbox' name='actif' {checked}> Membre actif</label></p>
            <p><button type='submit'>✅ Sauvegarder</button></p>
        </form>
        <p><a href='/gestion-membres/'>🔙 Retour liste membres</a></p>
    </body>
    </html>
    """)

def supprimer_membre(request, membre_id):
    """Supprimer un membre (requis pour évaluation)"""
    membre = get_object_or_404(Membre, id=membre_id)
    
    # Vérifier qu'il n'a pas d'emprunts en cours
    emprunts_actifs = membre.emprunt_set.filter(date_retour__isnull=True)
    if emprunts_actifs.exists():
        return HttpResponse(f"""
        <html>
        <body style='font-family: Arial; padding: 20px;'>
            <h1>❌ Erreur</h1>
            <p>Impossible de supprimer {membre.prenom} {membre.nom}</p>
            <p>Ce membre a encore {emprunts_actifs.count()} emprunt(s) en cours.</p>
            <p><a href='/gestion-membres/'>🔙 Retour</a></p>
        </body>
        </html>
        """)
    
    logger.info(f"Membre supprimé: {membre}")
    membre.delete()
    return redirect('gestion_membres')

@csrf_exempt
def creer_emprunt(request):
    """Créer un nouvel emprunt (requis pour évaluation)"""
    if request.method == 'POST':
        membre_id = request.POST.get('membre_id')
        type_media = request.POST.get('type_media')
        media_id = request.POST.get('media_id')
        
        membre = get_object_or_404(Membre, id=membre_id)
        
        # Vérifier si le membre peut emprunter
        if not membre.peut_emprunter():
            return HttpResponse("""
            <html><body style='font-family: Arial; padding: 20px;'>
                <h1>❌ Emprunt refusé</h1>
                <p>Ce membre ne peut pas emprunter (trop d'emprunts ou en retard)</p>
                <a href='/creer-emprunt/'>🔙 Retour</a>
            </body></html>
            """)
        
        # Récupérer le média selon son type
        media = None
        if type_media == 'livre':
            media = get_object_or_404(Livre, id=media_id)
            if media.disponible:
                emprunt = Emprunt.objects.create(membre=membre, livre=media)
                media.emprunter()
        elif type_media == 'dvd':
            media = get_object_or_404(DVD, id=media_id)
            if media.disponible:
                emprunt = Emprunt.objects.create(membre=membre, dvd=media)
                media.emprunter()
        elif type_media == 'cd':
            media = get_object_or_404(CD, id=media_id)
            if media.disponible:
                emprunt = Emprunt.objects.create(membre=membre, cd=media)
                media.emprunter()
        
        logger.info(f"Nouvel emprunt créé: {membre} - {media}")
        return redirect('gestion_emprunts')
    
    # Afficher le formulaire
    membres = Membre.objects.filter(actif=True)
    livres = Livre.objects.filter(disponible=True)
    dvds = DVD.objects.filter(disponible=True)
    cds = CD.objects.filter(disponible=True)
    
    options_membres = "".join([f"<option value='{m.id}'>{m.prenom} {m.nom}</option>" for m in membres])
    options_livres = "".join([f"<option value='livre:{l.id}'>{l.titre} ({l.auteur})</option>" for l in livres])
    options_dvds = "".join([f"<option value='dvd:{d.id}'>{d.titre} ({d.realisateur})</option>" for d in dvds])
    options_cds = "".join([f"<option value='cd:{c.id}'>{c.titre} ({c.artiste})</option>" for c in cds])
    
    return HttpResponse(f"""
    <html>
    <body style='font-family: Arial; padding: 20px;'>
        <h1>📚 Créer un emprunt</h1>
        <form method='post'>
            <p><label>Membre: 
                <select name='membre_id' required>
                    <option value=''>Choisir un membre...</option>
                    {options_membres}
                </select>
            </label></p>
            
            <p><label>Média: 
                <select name='media_choice' onchange='updateMedia(this)' required>
                    <option value=''>Choisir un média...</option>
                    {options_livres}
                    {options_dvds}
                    {options_cds}
                </select>
            </label></p>
            
            <input type='hidden' name='type_media' id='type_media'>
            <input type='hidden' name='media_id' id='media_id'>
            
            <p><button type='submit'>✅ Créer l'emprunt</button></p>
        </form>
        
        <script>
        function updateMedia(select) {{
            var value = select.value;
            if (value) {{
                var parts = value.split(':');
                document.getElementById('type_media').value = parts[0];
                document.getElementById('media_id').value = parts[1];
            }}
        }}
        </script>
        
        <p><a href='/gestion-emprunts/'>🔙 Retour emprunts</a></p>
    </body>
    </html>
    """)

def gestion_emprunts(request):
    """Gestion des emprunts (requis pour évaluation)"""
    emprunts = Emprunt.objects.all().order_by('-date_emprunt')
    
    html_emprunts = ""
    for emprunt in emprunts:
        media = emprunt.livre or emprunt.dvd or emprunt.cd
        statut = "❌ En retard" if emprunt.est_en_retard() else ("✅ Rendu" if emprunt.date_retour else "📚 En cours")
        statut_color = "red" if emprunt.est_en_retard() else ("green" if emprunt.date_retour else "orange")
        
        action = ""
        if not emprunt.date_retour:
            action = f"<a href='/retourner-emprunt/{emprunt.id}/'>📥 Marquer rendu</a>"
        
        html_emprunts += f"""
        <tr>
            <td>{emprunt.membre.prenom} {emprunt.membre.nom}</td>
            <td>{media.titre}</td>
            <td>{emprunt.date_emprunt}</td>
            <td>{emprunt.date_retour_prevue}</td>
            <td>{emprunt.date_retour or '-'}</td>
            <td style='color: {statut_color}'>{statut}</td>
            <td>{action}</td>
        </tr>
        """
    
    return HttpResponse(f"""
    <html>
    <body style='font-family: Arial; padding: 20px;'>
        <h1>📚 Gestion des Emprunts</h1>
        <p><a href='/creer-emprunt/'>➕ Créer un nouvel emprunt</a></p>
        
        <table border='1' style='border-collapse: collapse; width: 100%;'>
            <tr style='background: #f0f0f0;'>
                <th>Membre</th><th>Média</th><th>Emprunt</th><th>Retour prévu</th><th>Retour effectif</th><th>Statut</th><th>Action</th>
            </tr>
            {html_emprunts}
        </table>
        
        <p><a href='/dashboard/'>🏠 Retour dashboard</a></p>
    </body>
    </html>
    """)

def retourner_emprunt(request, emprunt_id):
    """Retourner un emprunt (requis pour évaluation)"""
    emprunt = get_object_or_404(Emprunt, id=emprunt_id)
    
    if not emprunt.date_retour:
        emprunt.retourner()
        logger.info(f"Emprunt retourné: {emprunt}")
    
    return redirect('gestion_emprunts')

@csrf_exempt
def ajouter_media(request):
    """Ajouter un nouveau média (requis pour évaluation)"""
    if request.method == 'POST':
        type_media = request.POST.get('type_media')
        titre = request.POST.get('titre')
        
        if type_media == 'livre':
            auteur = request.POST.get('auteur')
            Livre.objects.create(titre=titre, auteur=auteur)
        elif type_media == 'dvd':
            realisateur = request.POST.get('realisateur')
            DVD.objects.create(titre=titre, realisateur=realisateur)
        elif type_media == 'cd':
            artiste = request.POST.get('artiste')
            CD.objects.create(titre=titre, artiste=artiste)
        elif type_media == 'jeu':
            createur = request.POST.get('createur')
            JeuDePlateau.objects.create(titre=titre, createur=createur)
        
        logger.info(f"Nouveau {type_media} ajouté: {titre}")
        return redirect('catalogue')
    
    return HttpResponse("""
    <html>
    <body style='font-family: Arial; padding: 20px;'>
        <h1>➕ Ajouter un média</h1>
        <form method='post'>
            <p><label>Type: 
                <select name='type_media' onchange='updateForm(this)' required>
                    <option value=''>Choisir...</option>
                    <option value='livre'>📚 Livre</option>
                    <option value='dvd'>🎬 DVD</option>
                    <option value='cd'>🎵 CD</option>
                    <option value='jeu'>🎲 Jeu de plateau</option>
                </select>
            </label></p>
            
            <p><label>Titre: <input type='text' name='titre' required></label></p>
            
            <div id='extra-field'></div>
            
            <p><button type='submit'>✅ Ajouter</button></p>
        </form>
        
        <script>
        function updateForm(select) {
            var extraField = document.getElementById('extra-field');
            var type = select.value;
            
            if (type === 'livre') {
                extraField.innerHTML = '<p><label>Auteur: <input type="text" name="auteur" required></label></p>';
            } else if (type === 'dvd') {
                extraField.innerHTML = '<p><label>Réalisateur: <input type="text" name="realisateur" required></label></p>';
            } else if (type === 'cd') {
                extraField.innerHTML = '<p><label>Artiste: <input type="text" name="artiste" required></label></p>';
            } else if (type === 'jeu') {
                extraField.innerHTML = '<p><label>Créateur: <input type="text" name="createur" required></label></p>';
            } else {
                extraField.innerHTML = '';
            }
        }
        </script>
        
        <p><a href='/consultation/'>🔙 Retour catalogue</a></p>
    </body>
    </html>
    """)