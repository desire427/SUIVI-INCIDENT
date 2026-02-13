# Gestion de Tickets d'Assistance Technique

## Description

Ce projet est une application console de gestion d'incidents techniques. Elle permet aux utilisateurs de signaler des problèmes, de suivre l'avancement de leurs demandes et assure une gestion sécurisée des accès. L'objectif principal est de garantir que chaque utilisateur puisse gérer ses propres tickets, tandis que les administrateurs disposent d'une vue d'ensemble pour le traitement des incidents.

## Fonctionnalités Clés

### 1. Authentification et Sécurité
Le système intègre un module d'authentification robuste pour sécuriser l'accès à l'application.
- **Inscription** : Permet aux nouveaux utilisateurs de créer un compte. Les mots de passe sont hachés avant stockage pour garantir la confidentialité.
- **Connexion** : Vérification des identifiants pour accéder aux fonctionnalités.
- **Contrôle d'accès (RBAC)** :
  - **Utilisateur Standard** : Accès uniquement à ses propres tickets.
  - **Administrateur** : Accès à l'ensemble des tickets pour la gestion et la résolution.

### 2. Gestion des Incidents (Tickets)
L'application propose un cycle de vie complet pour les tickets :
- **Création** : L'utilisateur saisit un titre, une description détaillée et le niveau de priorité de l'incident.
- **Consultation** : Affichage de la liste des tickets avec leur ID, date de création, statut (Ouvert, En cours, Résolu, Fermé) et priorité.
- **Mise à jour** : Possibilité de modifier le statut d'un ticket (réservé aux administrateurs ou techniciens) ou d'ajouter des détails.

## Architecture Technique

Le projet est structuré de manière modulaire pour faciliter la maintenance :
- **Interface Console** : Menus interactifs guidant l'utilisateur.
- **Base de Données** : Stockage persistant des utilisateurs et des tickets.
- **Configuration** : Le fichier `con_bas.py` (non inclus dans le dépôt pour des raisons de sécurité) gère la connexion à la base de données.

## Prérequis

- Python 3.x installé.
- Un serveur de base de données (ex: MySQL, PostgreSQL).
- Les connecteurs Python appropriés (ex: `mysql-connector-python`).

## Installation

1. **Cloner le projet** :
   ```bash
   git clone https://github.com/desire427/SUIVI-INCIDENT.git
   ```

2. **Configurer la base de données** :
   - Créez la base de données et les tables nécessaires (Utilisateurs, Tickets).
   - Créez un fichier `con_bas.py` à la racine du projet avec vos paramètres de connexion :
     ```python
     # Exemple de contenu pour con_bas.py
     import mysql.connector

     def get_db_connection():
         return mysql.connector.connect(
             host="localhost",
             user="votre_user",
             password="votre_password",
             database="nom_de_la_base"
         )
     ```

3. **Lancer l'application** :
   ```bash
   python3 main.py
   ```

## Guide d'Utilisation

1. **Démarrage** : Lancez le script principal. Le menu d'accueil s'affiche.
2. **Authentification** :
   - Choisissez l'option **Inscription** si vous n'avez pas de compte.
   - Choisissez **Connexion** pour entrer vos identifiants.
3. **Menu Principal** (une fois connecté) :
   - **1. Déclarer un incident** : Formulaire pour créer un nouveau ticket.
   - **2. Mes Tickets** : Affiche l'historique de vos demandes.
   - **3. Gestion (Admin)** : Accès aux tickets de tous les utilisateurs (si vous avez les droits).
   - **4. Quitter** : Déconnexion et fermeture de l'application.

## Auteur
Alphonse Desire Haba