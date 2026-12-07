# Cabinet Médical

Application web de gestion d'un cabinet médical, développée avec **Django 5.2** et **Django REST Framework**. L'interface regroupe les médecins, les patients, les spécialités et les rendez-vous dans un parcours simple, avec une administration sécurisée et une API authentifiée.

> **Objectif** — centraliser la gestion des consultations, de la prise de rendez-vous jusqu'au suivi de leur statut.

## Fonctionnalités

| Espace | Fonctionnalités |
| --- | --- |
| Médecins | Liste, fiche détaillée, création et gestion des spécialités |
| Patients | Liste des patients et accès à leur historique de rendez-vous |
| Rendez-vous | Création, consultation, modification, annulation et suppression avec confirmation |
| Administration | Gestion des comptes, dossiers, rendez-vous, filtres et actions groupées |
| API REST | Endpoints CRUD authentifiés avec permissions Django par modèle |

### Règles métier

- Les téléphones et l'identifiant national comportent exactement 8 chiffres.
- Le numéro de licence d'un médecin comporte 6 caractères et est unique.
- La date de naissance d'un patient doit être passée.
- Un rendez-vous doit avoir une date future à sa création ou lorsque sa date est modifiée.
- Un médecin ne peut pas avoir deux rendez-vous au même créneau.
- Une ordonnance facultative doit être un fichier PDF.
- Un rendez-vous créé sans durée explicite dure 30 minutes.
- Les statuts sont **En attente**, **Confirmé** et **Annulé**.

## Démarrage rapide

### Prérequis

- Python 3.12 ou supérieur
- [uv](https://docs.astral.sh/uv/)

Depuis le dossier `myprojct_sarra_3A7`, dans PowerShell :

```powershell
uv sync
uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver 127.0.0.1:8000
```

Ouvre ensuite [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Si le port 8000 est déjà utilisé, lance le serveur sur un autre port :

```powershell
uv run python manage.py runserver 127.0.0.1:8001
```

Pour arrêter le serveur, utilise `Ctrl+C` dans le terminal.

## Pages de l'application

Remplace les identifiants d'exemple (`1`) par ceux présents dans ta base de données.

| Page | URL |
| --- | --- |
| Accueil / médecins | `/` |
| Liste des médecins | `/doctors/` |
| Ajouter un médecin | `/doctors/create/` |
| Détail d'un médecin | `/doctors/<id>/` |
| Liste des patients | `/patients/` |
| Rendez-vous d'un patient | `/patients/<patient_id>/appointments/` |
| Créer un rendez-vous | `/rdv/patient/<patient_id>/create/` |
| Détail d'un rendez-vous patient | `/patients/<patient_id>/appointments/<rdv_id>/` |
| Modifier un rendez-vous en attente | `/patients/<patient_id>/appointments/<id>/edit/` |
| Annuler un rendez-vous (POST) | `/patients/<patient_id>/appointments/<id>/cancel/` |
| Confirmer la suppression | `/patients/<patient_id>/appointments/<id>/delete/` |
| Tous les rendez-vous | `/rdv/` |
| Rendez-vous en attente | `/rdv/rendez-vous/en-attente/` |
| Rendez-vous confirmés | `/rdv/rendez-vous/confirme/` |
| Rendez-vous annulés | `/rdv/rendez-vous/annule/` |
| Détail d'un rendez-vous | `/rdv/<id>/` |
| Administration Django | `/admin/` |

Les anciennes routes sous `/account/` restent disponibles.

## Administration et groupe Secrétaire

Connecte-toi sur `/admin/` avec le superutilisateur créé lors du démarrage. Ajoute les spécialités avant de créer les médecins, puis les patients et les rendez-vous.

Après `migrate`, le groupe **Secrétaire** est créé automatiquement. Il peut consulter médecins, patients et spécialités, ainsi que consulter, créer et modifier les rendez-vous. Il ne dispose pas du droit de suppression. Pour donner accès à un membre de l'équipe, crée un compte non-superutilisateur et ajoute-le au groupe dans l'Admin.

## API REST

Les endpoints sont disponibles sous `/api/` et nécessitent une authentification :

| Ressource | Endpoint |
| --- | --- |
| Médecins | `/api/doctors/` |
| Patients | `/api/patients/` |
| Spécialités | `/api/specialties/` |
| Rendez-vous | `/api/appointments/` |

L'API prend en charge l'authentification de session Django et HTTP Basic. Les permissions Django sont vérifiées par modèle (`view`, `add`, `change`, `delete`). Les identifiants métier d'un médecin et d'un patient ne sont pas modifiables après leur création.

## Vérifications

```powershell
uv run python manage.py check
uv run python manage.py makemigrations --check --dry-run
uv run python manage.py test AccountApp AppointmentApp
```

## Structure du projet

```text
AccountApp/       Comptes, médecins, patients, spécialités et vues associées
AppointmentApp/   Rendez-vous, formulaires, vues, API et migrations
Templates/        Templates HTML partagés
workshop3A7/      Paramètres et routes du projet Django
manage.py         Commandes d'administration Django
```

## Configuration locale

La base SQLite et le serveur configurés dans le projet sont destinés au développement local. Avant tout déploiement, configure les paramètres adaptés à l'environnement, notamment `DEBUG`, `ALLOWED_HOSTS`, la clé secrète et le stockage des fichiers.
