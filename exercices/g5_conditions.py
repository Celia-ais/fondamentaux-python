# Guide 5 - Les conditions : faire décider votre programme

 
# ---Application 5.1---

stock = 4
seuil_alerte = 5

if stock < seuil_alerte:
    print("Alerte : réapprovisionner")
print(stock)


stock = 12
seuil_alerte = 5

if stock < seuil_alerte:
    print("Alerte : réapprovisionner")
print(stock)

### En mettant le print sous le if sa me met "IndentationError: expected an indented block after 'if' statement on line 12" 
###     qu'il y'a une erreur dans la redaction du python.

# ---Application 5.2---


print(input("Quelle est la quantite de produit disponible en stock? "))
print(f"La quantité de stock disponible est de {stock}")
if stock%2 >= 1: 
   print("La quantite de stock disponible est donc impair")
else: 
    print ("La quantite de stock disponible est donc pair")

# ---Application 5.3---

## print(input("Quelle est le montant de votre vente?"))
la_vente = float(input("Le montant de la vente est de :  "))
print (la_vente )


if la_vente < 10: 
    statut = "petite vente"
elif la_vente >= 10 and la_vente < 30:
    statut = "vente moyenne"
elif  la_vente >= 30 and la_vente < 60:
    statut = "grosse vente"
elif la_vente >= 60:
    statut = "vente exeptionnel "
print(f"La vente effectuer correspond à {statut}.")


### Pour 9.99 c'est une petit evente , pour 10, 29.99 et 30 c'est une vente moyenne et pour 60 c'est une vente exeptionnel.

### 1. 
la_vente = float(input("Le montant de la vente est de :  "))
print (la_vente )

if la_vente >= 10 and la_vente < 30:
    statut = "vente moyenne"
elif  la_vente >= 30 and la_vente < 60:
    statut = "grosse vente"
elif la_vente >= 60:
    statut = "vente exeptionnel "
elif la_vente < 10: 
    statut = "petite vente"
print(f"La vente effectuer correspond à {statut}.")

la_vente = float(input("Le montant de la vente est de :  "))
print (la_vente )

if  la_vente >= 30 and la_vente < 60:
    statut = "grosse vente"
elif la_vente >= 10 and la_vente < 30:
    statut = "vente moyenne"
elif la_vente >= 60:
    statut = "vente exeptionnel "
elif la_vente < 10: 
    statut = "petite vente"
print(f"La vente effectuer correspond à {statut}.")


### Non il n'y a pas de changement puisque mes conditions sont limiter 
### Il est indispensable de tester les limites car parfois les conditions ne sont pas assez limiter, du coup les valeurs utiliser se classeront sous plusieurs conditions 


# ---Application 5.4---

montant_commande = float(input("Le montant de la vente est de :  "))
lieu_livraison = (input("Le lieu de livraison est : "))

lieu_livraison = lieu_livraison.strip().lower()

if montant_commande > 60:
    livraion = 0
elif lieu_livraison == "clermont-ferrand":
    livraion = 3
else:
    livraion = 6.50

totale = livraion + montant_commande
print(f"Le prix de la livraison est de {livraion} € avec un prix totale de {totale}€")


# ---Application 5.5---

prix_saisi = "   "

if prix_saisi: 
    print(prix_saisi)

prix_saisi = prix_saisi.strip()

### Un espace peut être considére comme un valeur, une donnée brut,  ce qui peut induir en erreur l'analyse 


# ---Activité de fin de guide---

liste_erreur = []

vente = {"id": "V053", "magasin": "Clermont", "produit": "Carottes", "quantite": "2", "prix": " 2.10"}

if  not (vente["id"].startswith("V") and len(vente["id"]) == 4):
    liste_erreur.append("Identifiant non valide")

if  vente["magasin"].strip().capitalize() not in ["Clermont", "Riom", "Issoire"]:
    liste_erreur.append("Magasin inconnu")

if not vente["quantite"].strip() :
    liste_erreur.append("Quantité manquante")
    vente["quantite"] = 0
else: 
    vente["quantite"] = int(vente["quantite"])

if  vente["quantite"] <= 0:
    liste_erreur.append("Quantité négatif ou null")

if not vente["prix"].strip():
    liste_erreur.append("Prix manquant")
    vente["prix"] = 0
else: 
    vente["prix"] = float(vente["prix"].replace(",","."))


if not ( vente["prix"] >= 0.10 and vente["prix"] <= 100):
    liste_erreur.append("Prix hors limite")

if not liste_erreur:
    print(f"Vente {vente["id"]} valide : montant { vente["quantite"] * vente["prix"]} €")
else:
    print(f"Vente {vente['id']} rejetée : {liste_erreur[0]}")

print(liste_erreur)


### 1. J'ai rediger 6 conditions, On tester tout les chemins des programme en utilisant plusieurs valeurs dans prix et quantite ( en mettant des prix nul, vide...
### 2. Le resultat est " Vente V053 valide : montant 4.2 € "
### 3.Avec les metiers car tour depend du domaine d'activité se trouve le ou la Data analyst, ne fais qu'executer la demande des metiers.