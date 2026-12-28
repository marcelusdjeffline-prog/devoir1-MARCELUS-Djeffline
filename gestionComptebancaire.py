solde = 5000
password_pin = "1234"
tentatives = 0
password_saisi = ""
depots = 0
retraits = 0
virements = 0

while tentatives < 3 and password_saisi != password_pin:
    password_saisi = input("Entrez votre code PIN : ")
    if password_saisi != password_pin:
        tentatives = tentatives + 1
        print("Code PIN incorrect !")
        print("Tentatives restantes :", 3 - tentatives)

if password_saisi != password_pin:
    print("Compte bloqué")
else:
    print("Connexion réussie !")


    choix = 0
    while choix != 6:
        print("\n===== GESTION COMPTE BANCAIRE =====")
        print("|    1. Consulter le solde   |")
        print("|    2. Dépôt                |")
        print("|    3. Retrait              |")
        print("|    4. Virement             |")
        print("|    5. Voir  les opérations |")
        print("|    6. Quitter              |")
        print("=====================================")
        choix = int(input("Faites votre choix : "))
        match choix:
            case 1:
                print("Votre solde est :", solde, "gourdes")
            case 2:
                montant = float(input("Montant du dépôt : "))
                while montant <= 0:
                    print("Montant invalide !")
                    montant = float(input("Entrez un montant positif : "))
                solde = solde + montant
                depots = depots + 1
                print("Dépôt effectué avec succès !")
                print("Nouveau solde :", solde)
            case 3:
                montant = float(input("Montant du retrait : "))
                while montant <= 0:
                    print("Montant invalide !")
                    montant = float(input("Entrez un montant positif : "))
                if montant <= solde:
                    solde = solde - montant
                    retraits = retraits + 1
                    print("Retrait effectué avec succès !")
                    print("Nouveau solde :", solde)
                else:
                    print("Solde insuffisant !")
            case 4:
                montant = float(input("Montant du virement : "))
                while montant <= 0:
                    print("Montant invalide !")
                    montant = float(input("Entrez un montant positif : "))
                frais = montant * 0.02
                total = montant + frais
                if total <= solde:
                    solde = solde - total
                    virements = virements + 1
                    print("Virement effectué avec succès !")
                    print("Montant :", montant)
                    print("Frais :", frais)
                    print("Total débité :", total)
                    print("Nouveau solde :", solde)
                else:
                    print("Solde insuffisant !")
            case 5:
                print("\n===== HISTORIQUE DES OPÉRATIONS =====")
                print("Nombre de dépôts :", depots)
                print("Nombre de retraits :", retraits)
                print("Nombre de virements :", virements)
            case 6:
                print("Merci d'avoir utilisé nos services !")
            case _:
                print("Choix invalide !")
