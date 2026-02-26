from Menu import Menu
from utilisateur import Utilisateur

# from bd import get_connection

# # conn=get_connection()

# # if conn.is_connected():
# #     print("connection reussi")
menu=Menu()
def auth():
    while True:
        print("1: Inscription utilisateur \n" \
                "2: Se connecter \n")
        
        choix = input("entrez votre choix :")

        match choix:
            case "1":
                nom = input("nom :")
                prenom = input("prenom :")
                email = input("email :")
                mdp = input("mot de passe :")
    
                utilisateur = Utilisateur(nom, prenom, email, mdp)
                menu.bibliotheque.inscription(utilisateur)
                
            case "2":

                email = input("email :")
                mdp = input("mot de passe :")
                if menu.bibliotheque.se_connecter(email, mdp):
                    return menu.executer()
                else:
                    print("email ou mot de pass incorrect")    

            case _:
                print("choix invalide")


auth()                   
    






























