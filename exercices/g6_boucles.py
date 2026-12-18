#   Guide 6 - Les boucles : automatiser les traitements répétitifs

# ---Application 6.1---

produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"]

for elements in produits:
    print (f"Produit : {elements.upper()}")


volcan = ["V", "O", "L", "C", "A", "N"]

for elements in volcan:
    print (elements)


prix = [3.20, 2.10, 9.90, 3.50, 4.50]
for prix_unique in prix : 
    tva =  5.5/100
    print (f"Le prix TTC de {prix_unique}€  de {prix_unique *(1+ tva):.2f}€ ")

###  En ajoutant la valeur, je n'ai modifier aucune ligne de code, Avec ligne par produit sa aurais été beaucoup plus long.

# ---Application 6.2---

pot_de_miel = 9.90
prix = float(pot_de_miel)
for pot_de_miel in range (1, 10):
    print(f"{pot_de_miel} pots : {pot_de_miel * prix :.2f} €")


top_produits = ["Fromage de chèvre", "Miel de montagne", "Jus de pomme"]
for rang, produits in enumerate(top_produits, start=1):
    print(f"{produits} est numero {rang} du classement ")


# ---Application 6.3---

quantites = [6, 2, 8, 3, 8, 1]
prix = [3.20, 2.10, 1.50, 4.20, 3.50, 9.90]
quantite_totale = 0
for quantite in quantites: 
    quantite_totale = quantite_totale + quantite
print(f"La quantité totale est de {quantite_totale}")

ca_totale = 0 
for  i  in range(len(quantites)):
    ca_totale = ca_totale + quantites[i] * prix[i]
print (f"Le chiffre d'affaire totale est de {ca_totale}€")

plus_petit = quantite 
for quantite in quantites: 
    if quantite < plus_petit:
        plus_petit = quantites
print(plus_petit)


### En ajoutant une valeurs au prix, le CA totale ne change pas le resultat reste le même.


# ---Application 6.4---

quantites = ["6", "", "8", "deux", "3", "-5", "4"]
quantite_vide = 0 


for element in quantites:
   if not element.strip():
       quantite_vide = quantite_vide + 1
print(quantite_vide)

quantites_valides = [] 

for element in quantites:
    if element.isdigit():
        quantites_valides.append(int(element))
print(quantites_valides)

valeur_rejetees = 0
for element in quantites:
    if not element.isdigit():
        valeur_rejetees = valeur_rejetees + 1

print(f" Le nombre de valeurs rejetées est de :{valeur_rejetees}) et le taux de rejet est de {valeur_rejetees/len(quantites):.1%}")

### 1. Faire en sorte à ce que les valeurs completer son rediger sous la bonne forme, que pour certaine données le format float oun int est obligatoire.
### 2. Oui sa peu pauser problème dans le cas ou ici on parle de quantité mais si cela aurais été une liste de prix le 3.0 ne serais pas comptabiliser.



# ---Application 6.5--

stock = {"Pommes": 34, "Carottes": 3, "Miel de montagne": 12, "Jus de pomme": 0, "Yaourt nature": 4}

for produit, quantites in stock.items(): 
    print (f"{produit} : {quantites}")


a_commander = []
for produit in stock:
    if quantites == 0:
        print(f"{produit} : RUPTURE")
        a_commander.append(produit)
    elif quantites < 5:
        print(f"{produit} : À COMMANDER")
        a_commander.append(produit)
print("La liste de produit à commander est : ")
print(" - ".join(a_commander))


# ---Application 6.6---

ventes = [
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 6, "prix": 3.20},
    {"produit": "Miel de montagne", "categorie": "Épicerie", "quantite": 3, "prix": 9.90},
    {"produit": "Carottes", "categorie": "Fruits et légumes", "quantite": 2, "prix": 2.10},
    {"produit": "Lentilles vertes", "categorie": "Épicerie", "quantite": 8, "prix": 4.20},
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 4, "prix": 3.20},
]

nb_ventes_categorie = {}
for vente in ventes:
    categorie = vente["categorie"]
    if categorie not in nb_ventes_categorie:
        nb_ventes_categorie [categorie]= 1
    else:
        nb_ventes_categorie[categorie] += 1
    print(nb_ventes_categorie)


quantite_vendu = {}
for vente in ventes: 
    produit = vente["produit"]
    if produit not in quantite_vendu:
        quantite_vendu[produit] = vente["quantite"]
    else: 
        quantite_vendu[produit] += vente["quantite"]
print(quantite_vendu)

##quantite_vendu = {}
##for vente in ventes: 
##    produit = vente["produit"]
##    if produit not in quantite_vendu:
##        quantite_vendu[produit] = 0
##
##    quantite_vendu[produit] += vente["quantite"]
## print(quantite_vendu)


ca_categorie ={}
for vente in ventes:
    categorie = vente["categorie"]
    if categorie not in ca_categorie:
        ca_categorie[categorie] = 0
    else:  
        ca_categorie[categorie] +=  float(vente["quantite"] * vente["prix"])
print(f"{ca_categorie}")

print(f"La categorie qui rapporte le plus est {max(ca_categorie)}")

### 1. Dans la premiere boucle on calculer le nombre de vente par categorie(regrouper les categories ) tant dis que dans la 2 on a calculer la quantite vendu pour chauque produit (regrouper les produits ) et enfin pour la derniere le ca par categorie(regrouper par categorie)
###     Ce qui reste identique est c'est le goupement qu'on utilise et ce qui change c'est la calcul qu'on utilise.
### 2. Ce motif correspond au groupe by dans sql 

# ---Application 6.7---


vitrine = 480
nb_semaine = 0
while vitrine >= 35: 
    vitrine -= 35
    nb_semaine += 1
print (f"Le nombre de de semaine necéssaire est de {nb_semaine} et il restera donc {vitrine}€")

prix_semaine = 35
for semaine in range (1, nb_semaine+1):
    print (f"{semaine} Semaine : {semaine * prix_semaine }€")


quantite = input("Quelle est la quantité : ")
while not quantite.isdigit():
    
quantite > 0 and quantite == int(quantite) 
print(quantite)

## a revenir 

# ---Application 6.8---

montants = [19.2, 4.2, 59.4, 33.6, 73.2, 7.5]

for position, montant in enumerate(montants):
    if  montant >= 50:
        print(f"La première grosse vente est de {montant} € qui se trouve en {position + 1} position")
        break
else:
    print (f"Aucune grosse vente")


### La consigne etait d'afficher le montant de la première et sa position si on aurais pas mis le break python nous aurais afficher tout les montants supérieur à 50.µ


print(f"La première vente ")

# ---Activité de fin de guide---

ventes = [
    {"id": "V001", "jour": "lundi", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V002", "jour": "lundi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 3, "prix": 9.90},
    {"id": "V005", "jour": "lundi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "jour": "lundi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
    {"id": "V013", "jour": "mardi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 7, "prix": 9.90},
    {"id": "V016", "jour": "mardi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V019", "jour": "mardi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 8, "prix": 5.80},
    {"id": "V021", "jour": "mercredi", "magasin": "Clermont", "produit": "Pommes", "quantite": 7, "prix": 3.20},
    {"id": "V026", "jour": "mercredi", "magasin": "Riom", "produit": "Fromage de chèvre", "quantite": 2, "prix": 5.80},
    {"id": "V030", "jour": "mercredi", "magasin": "Issoire", "produit": "Carottes", "quantite": 4, "prix": 2.10},
]


for vente in ventes: 
    vente["montant"] =  round (vente["prix"] * vente["quantite"], 2)
print(ventes)


ca = 0
for vente in ventes:
    ca += vente["montant"]
montant_moyen = ca / len(ventes)
print(f"Le chiffre d'affaire totale est de {ca:.2f}€ avec un montant moyen par vente de {montant_moyen:.2f}€ ")

ca_magasin = {}
for vente in ventes:
    magasin = vente["magasin"]
    if magasin not in ca_magasin:
        ca_magasin[magasin] = 0
    ca_magasin[magasin] += vente["montant"]

print(f"Le chiffre d'affaire pour chaque magasin est {ca_magasin}")

ca_jour = {}
for vente in ventes:
    jour = vente["jour"]
    if jour not in ca_jour:
        ca_jour[jour] = 0
    ca_jour[jour] += vente["montant"]
print(f"Le chiffre d'affaire par jour est {ca_jour}")

produits_clermont = set()
produits_issoire = set()
for vente in ventes:
    produit = vente["produit"]
    magasin = vente["magasin"]
    if magasin == "Clermont":
        produits_clermont.add(produit)
    elif magasin == "Issoire":
        produits_issoire.add(produit)
print(f"Les produits vendu à Clermont et a Issoire sont : {produits_clermont & produits_issoire}")


gros_montant = {"id": "","montant": 0}
for vente in ventes: 
    montant = vente["montant"]
    id = vente["id"]
    if montant >  gros_montant["montant"]:
       gros_montant["montant"] = montant
       gros_montant["id"] = id
print(gros_montant)


