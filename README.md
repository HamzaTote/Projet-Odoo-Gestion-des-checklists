TOTE Hamza - 5IIR G2

## 📋 TP Gestion des Checklists (Odoo 17)

Ce module est une application autonome pour Odoo 17 permettant de créer, gérer et suivre des listes de contrôle (Checklists) avec un calcul automatique de l'avancement.

Il a été développé dans un but pédagogique pour maîtriser les relations One2many, les champs calculés (Compute fields) et les vues interactives.

## ✨ Fonctionnalités

Gestion de Checklists : Création de listes de tâches (ex: "Procédure d'ouverture", "Onboarding employé").

Interface Ergonomique : Ajout de tâches directement dans la fiche via une vue liste éditable (editable="bottom").

Suivi en Temps Réel :

Calcul automatique du pourcentage d'avancement.

Barre de progression visuelle (widget="progressbar").

Responsabilité : Assignation d'un responsable par checklist.

Archivage : Possibilité d'activer/désactiver les checklists obsolètes.

## 🛠 Architecture Technique

Ce module respecte l'architecture MVC d'Odoo et implémente les concepts suivants :

### Modèles Relacionnels :

tp.checklist (Parent) 1️⃣ ↔ ♾️ tp.checklist.line (Enfant).

Utilisation de champs One2many et Many2one.

### Champs Calculés (Computed Fields) :

Utilisation du décorateur @api.depends pour surveiller les changements d'états des lignes.

Algorithme de calcul de pourcentage dynamique.

### Vues XML :

Form View : Utilisation de notebook (onglets) et de group.

Tree View : Vue liste avec widgets (progressbar, boolean_toggle).


## 📂 Structure du Module

```
tp_gestion_checklists/
├── models/
│   ├── __init__.py
│   └── checklist.py       # Logique métier (Parent & Enfant)
├── security/
│   └── ir.model.access.csv # Droits d'accès (ACL)
├── views/
│   └── checklist_views.xml # Définition des Menus, Actions, Formulaire et Liste
├── __init__.py
└── __manifest__.py        # Déclaration du module
```
