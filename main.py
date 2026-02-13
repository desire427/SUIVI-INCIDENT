from con_bas import *

# STOCKER L'UTILISATEUR CONNECTE
utilisateur_connecte = None


# FONCTION POUR ENREGISTRER UN TICKET
def enregister_ticket():
    global utilisateur_connecte
    if utilisateur_connecte is None:
        print("Vous devez etre connecte !")
        return
        
    titre = input("Entrez le titre du ticket : ")
    description = input("Entrez la description du ticket : ")
    urgence = input("Entrez l'urgence du ticket (basse, moyenne, haute, critique) : ")

    sql = "INSERT INTO TICKET (id_user, titre, description, urgence, statut) VALUES (%s, %s, %s, %s, %s)"
    val = (utilisateur_connecte, titre, description, urgence, 'En attente')
    cursor.execute(sql, val)
    conn.commit()
    print("Ticket enregistré avec succès !")


# FONCTION POUR AFFICHER TOUS LES TICKETS (ADMIN)
def afficher_tous_tickets():
    sql = """
        SELECT u.id_user, u.nom, u.prenom, u.role, id_ticket, t.titre, t.statut, t.description, t.urgence
        FROM USER u
        JOIN TICKET t ON u.id_user = t.id_user;
    """
    cursor.execute(sql)
    result = cursor.fetchall()
    for row in result:
        print(f"\nID: {row[0]} | Nom: {row[1]} | Prénom: {row[2]} | Role: {row[3]} | ID_Ticket: {row[4]} | Titre: {row[5]} | Statut: {row[6]} | Description: {row[7]} | Urgence: {row[8]}")


# FONCTION POUR AFFICHER MES TICKETS (UTILISATEUR)
def afficher_mes_tickets():
    global utilisateur_connecte
    if utilisateur_connecte is None:
        print("Vous devez etre connecte !")
        return
        
    sql = """
        SELECT u.id_user, u.nom, u.prenom, u.role, t.titre, t.statut, t.description, t.urgence
        FROM USER u
        JOIN TICKET t ON u.id_user = t.id_user
        WHERE u.id_user = %s;
    """
    val = (utilisateur_connecte,)
    cursor.execute(sql, val)
    result = cursor.fetchall()
    if result:
        for row in result:
            print(f"\nID: {row[0]} | Nom: {row[1]} | Prénom: {row[2]} | Role: {row[3]} |titre: {row[4]} | Statut: {row[5]} | Description: {row[6]} | Urgence: {row[7]}")
    else:
        print("Aucun ticket trouve.")


# FONCTION D'INSCRIPTION
def inscription():
    nom = input("Entrez votre nom : ")
    prenom = input("Entrez votre prenom : ")
    while True:
        email = input("Entrez votre email : ").replace(" ", "").lower()
        if "@" in email and "." in email and ("com" in email or "fr" in email or "net" in email or "org" in email):
            break
        print("Email invalide !")
    
    mot_de_passe = input("Entrez votre mot de passe : ")
    sel = bcrypt.gensalt()
    mot_de_passe_hash = bcrypt.hashpw(mot_de_passe.encode('utf-8'), sel)
    sql = "INSERT INTO USER (nom, prenom, email, mot_de_passe) VALUES (%s, %s, %s, %s)"
    val = (nom, prenom, email, mot_de_passe_hash)
    cursor.execute(sql, val)
    conn.commit()
    print("Inscription reussie !")
    menu_principal()


# FONCTION DE CONNEXION
def connexion():
    global utilisateur_connecte
    while True:
        email = input("Entrez votre email : ").replace(" ", "").lower()
        if "@" in email and "." in email and ("com" in email or "fr" in email or "net" in email or "org" in email):
            break
        print("Email invalide !")
    mot_de_passe = input("Entrez votre mot de passe : ")
    sql = "SELECT * FROM USER WHERE email = %s"
    val = (email,)
    cursor.execute(sql, val)
    result = cursor.fetchone()
    
    if result:
        mot_de_passe_hash = result[5]
        if bcrypt.checkpw(mot_de_passe.encode('utf-8'), mot_de_passe_hash.encode('utf-8')):
            print("Connexion reussie !")
            utilisateur_connecte = result[0]
            if result[4] == "admin":
                menu_admin()
            else:
                menu_utilisateur()
        else:
            print("Email ou mot de passe incorrect !")
    else:
        print("Email ou mot de passe incorrect !")


# RESOUDRE UN PROBLEME DE TICKET DES USER
def resoudre_ticket():
    afficher_tous_tickets()
    id_ticket = int(input("Entrez l'ID du ticket à resoudre : "))
    sql = "UPDATE TICKET SET statut = %s WHERE id_ticket = %s"
    val = ('Resolu', id_ticket)
    cursor.execute(sql, val)
    conn.commit()
    print("Ticket résolu avec succès !")
    menu_admin()



# AJOUTER UTILISATEUR
def ajouter_utilisateur():
    nom = input("Entrez le nom de l'utilisateur : ")
    prenom = input("Entrez le prénom de l'utilisateur : ")
    while True:
        email = input("Entrez votre email : ").replace(" ", "").lower()
        if "@" in email and "." in email and ("com" in email or "fr" in email or "net" in email or "org" in email):
            break
        print("Email invalide !")
    mot_de_passe = input("Entrez le mot de passe de l'utilisateur : ")
    role = input("Entrez le rôle de l'utilisateur (admin, appreant) : ")
    sel = bcrypt.gensalt()
    mot_de_passe_hash = bcrypt.hashpw(mot_de_passe.encode('utf-8'), sel)
    
    sql = "INSERT INTO USER (nom, prenom, email, mot_de_passe, role) VALUES (%s, %s, %s, %s, %s)"
    val = (nom, prenom, email, mot_de_passe_hash, role)
    cursor.execute(sql, val)
    conn.commit()
    print("Utilisateur ajouté avec succès !")
    menu_admin()


# LISTE DE TOUS LES UTILISATEURS
def liste_utilisateurs():
    sql = "SELECT id_user, nom, prenom, email, role FROM USER"
    cursor.execute(sql)
    result = cursor.fetchall()
    print("\nLISTE DES UTILISATEURS")
    print("========================\n")
    for row in result:
        print(f"ID: {row[0]} | Nom: {row[1]} | Prénom: {row[2]} | Email: {row[3]} | Role: {row[4]}")
    return result


# FONCTION POUR MODIFIER UTILISATEUR
def modifier_utilisateur():
    per = liste_utilisateurs()
    id_user = int(input("Entrez l'ID de l'utilisateur à modifier : "))
    utilisateur_trouve = False
    for p in per:
        if p[0] == id_user:
            utilisateur_trouve = True
            nom = input("Entrez le nouveau nom de l'utilisateur : ")
            prenom = input("Entrez le nouveau prénom de l'utilisateur : ")
            role = input("Entrez le nouveau rôle de l'utilisateur (admin, appreant) : ")
            sql = "UPDATE USER SET nom = %s, prenom = %s, role = %s WHERE id_user = %s"
            val = (nom, prenom, role, id_user)
            cursor.execute(sql, val)
            conn.commit()
            print("Utilisateur modifié avec succès !")
            menu_admin()
            return
    if not utilisateur_trouve:
        print("Utilisateur non trouvé !")
        menu_admin()


# FONCTION POUR SUPPRIMER UTILISATEUR
def supprimer_utilisateur():
    per = liste_utilisateurs()
    id_user = int(input("Entrez l'ID de l'utilisateur à supprimer : "))
    for p in per:
        if p[0] == id_user:
            sql = "DELETE FROM USER WHERE id_user = %s"
            val = (id_user,)
            cursor.execute(sql, val)
            conn.commit()
            print("Utilisateur supprimé avec succès !")
            menu_admin()
            return
    print("Utilisateur non trouvé !")
    menu_admin()


# INTERFACE ADMIN
def menu_admin():
    print("\nMENU ADMINISTRATEUR")
    print("====================")
    print("1. Afficher l'historique")
    print("2. Ajouter un utilisateur")
    print("3. Modifier un utilisateur")
    print("4. Supprimer un utilisateur")
    print("5. Afficher tous les utilisateurs")
    print("6. Resoudre un ticket")
    print("7. Retourner au menu de connexion")
    print("====================\n")
    choix = input("Entrez votre choix : ")
    match choix:
        case "1":
            afficher_tous_tickets()
            menu_admin()
        case "2":
            ajouter_utilisateur()
        case "3":
            modifier_utilisateur()
        case "4":
            supprimer_utilisateur()
        case "5":
            liste_utilisateurs()
            menu_admin()
        case "6":
            resoudre_ticket()
        case "7":
            menu_principal()
        case _:
            print("Choix invalide !")
            menu_admin()


# INTERFACE UTILISATEUR
def menu_utilisateur():
    print("\nMENU UTILISATEUR")
    print("====================")
    print("1. Afficher mes tickets")
    print("2. Ajouter un ticket")
    print("3. Retourner au menu principal")
    print("====================\n")
    choix = input("Entrez votre choix : ")
    match choix:
        case "1":
            afficher_mes_tickets()
            menu_utilisateur()
        case "2":
            enregister_ticket()
            menu_utilisateur()
        case "3":
            menu_principal()
        case _:
            print("Choix invalide !")
            menu_utilisateur() 


# MENU PRINCIPAL
def menu_principal():
    print("\nMENU DE CONNEXION")
    print("====================")
    print("1. S'inscrire")
    print("2. Se connecter")
    print("3. Quitter")
    print("====================\n")
    choix = input("Entrez votre choix : ")

    match choix:
        case "1":
            inscription()
        case "2":
            connexion()
        case "3":
            print("Au revoir !")
            # FERMETURE DE LA CONNEXION
            cursor.close()
            conn.close()
            exit()
        case _:
            print("Choix invalide !")
            menu_principal()
        
menu_principal()