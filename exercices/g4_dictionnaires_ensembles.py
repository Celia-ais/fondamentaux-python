#   Guide 4 - Dictionnaires et ensembles : structurer et dédoublonner


# ---Application 4.1---


prix = {"Pommes": 3.20,"Carottes": 2.10, "Lentilles vertes" : 4.20, "Miel de montagne": 9.90}
produit = ("Pommes","Carottes","Lentilles vertes","Miel de montagne")
print(prix)
print(len(prix))

###  L'avantage c'est qu'on puisse modifier les valeurs comme on le souhiate contrairement au tuple


# ---Application 4.2---

print(prix["Miel de montagne"])

### print(prix["Kiwi"])"  --> KeyError: 'Kiwi "

prix_inconnu = prix.get("Kiwi")
print(prix_inconnu) 

quantite_pommes = 4
prix_pommes = quantite_pommes * prix.get("Pommes")
print(prix_pommes)

### Quand on sais il y'a quoi exactement comme cle, comme pour le kiwi si j'ai une grosse liste de plusieurs produit trouver une quantite que j'ai pas sa serais compliquer.



# ---Application 4.3---

stock = {"Pommes": 40, "Carottes": 25, "Miel de montagne": 12}
stock["Jus de pomme"] = 30
stock["Jus de pomme"] = 30
stock["Pommes"] = stock["Pommes"] - 6

retire = stock.pop("Miel de montagne")
print(retire)
print(stock)

###  Non il ne contient qu'un seul jus de pomme.


# ---Application 4.4---

ca_categories = {"Crèmerie": 338.60, "Épicerie": 307.20, "Boissons": 152.70, "Fruits et légumes": 134.60}

print(list(ca_categories.keys()))
print(list(ca_categories.values()))


print (f"Le chiffre d'affaire totale est de : {sum(ca_categories.values())} € ,la  catégorie la plus vendue est : {min(ca_categories.keys())} et la catégorie la moin vendue est : {max(ca_categories.keys())}")

la_part_cremerie = ca_categories["Crèmerie"] / sum(ca_categories.values())
print (f" La part de la crèmerie dans le ca est de :{la_part_cremerie:.1%}")

# ---Application 4.5---

ventes = [
    {"id": "V001", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V005", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
]

ventes.append({"id": "V013", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 7, "prix": 9.90})
print(ventes[-1])

premiere = ventes[0]
premiere["montant"] =  premiere["quantite"] * premiere["prix"]
print(premiere)

### Pour automatiser le calcul, pour calculer le montant de toutes les ventes, il aurais fallut faire une boucle  


# ---Application 4.6---

clients = ["C12", "C07", "C12", "C33", "C07", "C12", "C41", "C33", "C05","C50"]

clients_differents = set(clients)
print (f" Il y a {len(clients)} de passage en caisse et {len(clients_differents)}")

clients_differents.add("C50")
print(clients_differents)
clients.append("C50")
print(clients)
clients_differents.add("C12")
print(clients_differents)

clients_differents.discard("C99")
## clients_differents.remove("C99")
print(clients_differents)
### Pour discard sa me remet la liste tel quelle est en revanche quand je print remove sa me met " KeyError: 'C99'"
###     Enfaite discard sa enleve la valeurs sans aller chercher la valeurs tant dis que remove cette fonction cherche la valeur pour pouvoir la supprimer

### Parce que dans certain cas une ligne correspond a une valeurs, un produit ce qui peut porter a confusion 
###     Confondre la vente par exemple avec le produits sa pourrais fausser un inventaire.


# ---Application 4.7---

clients_janvier = {"C05", "C07", "C12", "C33", "C41"}
clients_fevrier = {"C07", "C12", "C50", "C61"}

print (f"Les client fidèle sont les clients {sorted(clients_janvier & clients_fevrier)}")

print(f"Les clients qui sont venue en janvier mais pas en février sont les clients : {sorted(clients_janvier - clients_fevrier)}")

print(f"Les nouveaux clients du moi de février sont {sorted(clients_fevrier - clients_janvier)}")

print(f"Sur les mois de Janvier et Février il y a {sorted(clients_janvier ^ clients_fevrier)} qui sonts differents sur les deux mois")

taux_de_fidelisation = len(sorted(clients_janvier & clients_fevrier)) / len(clients_janvier)
print (f" Le taux de fidélisation  est de {taux_de_fidelisation:.1%}" )

### Non ce sont deux resultat  different clients_janvier - clients_fevrier on cherche a savoir quelle client on a eu en janvier mais pas en février tant dis que clients_fevrier - clients_janvier
###     a l'inverse permet de savoir quelle client on a eu en février qu'on avais pas en janvier

# ---Activité de fin de guide---

stock_riom = {"Pommes": 30, "Yaourt nature": 48, "Jus de pomme": 24, "Eau gazeuse": 60}
prix = {"Pommes": 3.20, "Yaourt nature": 1.50, "Jus de pomme": 3.50, "Eau gazeuse": 0.90, "Miel de montagne": 9.90}
produits_vendus_riom = ["Yaourt nature", "Jus de pomme", "Pommes", "Eau gazeuse", "Yaourt nature", "Pommes", "Jus de pomme", "Yaourt nature", "Eau gazeuse", "Pommes"]

stock_riom["Miel de montagne"] =  10


stock_riom["Yaourt nature"] = stock_riom["Yaourt nature"] - 5
stock_riom["Jus de pomme"] = stock_riom["Jus de pomme"] - 8

valeur_stock_pomme = stock_riom["Pommes"] * prix["Pommes"]
print (f" La valeur des pommes en stock  est de {valeur_stock_pomme} ")

valeur_stock_miel = stock_riom["Miel de montagne"] * prix["Miel de montagne"]
print (f" La valeur du miel en stock  est de {valeur_stock_miel} ")


print(f"Le nombre de ventes est de {len(produits_vendus_riom)} et le nombre de produits differents vendus est de {len(set(stock_riom))}")

set(prix.keys()) 
set(produits_vendus_riom)

print (f"Les produits qui n'ont jamais été vendus sont :{set(prix.keys()) - set(produits_vendus_riom)}")
print (f"Les produits qui sont en stock et qui ont déjà été vendu sont :{sorted(set(stock_riom.keys()) & set(produits_vendus_riom))}")


print(stock_riom)
print (f"Le produit le plus stocké est : {max(stock_riom,key=stock_riom.get)}")

### 1.Il faudrais faire des boucle pour automatiser la mise à jour du stock 
### 2. Les structure de données que j'ai le plus utiliser ici sont le dictionnaire et les listes 