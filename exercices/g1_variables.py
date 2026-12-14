# Guide 1 - Variables, types et opérateurs

##      Application 1.1

produit = "Miel de montagne"
quantite = 3
prix_unitaire = 9.90
print (produit)
print(quantite)
print(prix_unitaire)
stock = 5 + 12
print (stock)

### 1. La valeur n'a pas changé, elle est rester elle même, c'est juste une suppression des 0 inutile.
### 2. A mon avis python commence avec le calcul direct ou il remplace la valeur stock par 5 puis ensuite effectue le calcul.

##      Application 1.2

ville ="Issoire"
nb_clients = 54
panier_moyen = 17.28
objectif_atteint = False
code_postale = "63500"
print(type(ville))
print(type(nb_clients))
print(type(panier_moyen))
print(type(objectif_atteint))
print(type(code_postale))



### 1.Le code postale est considéré comme un texte, et non un simple nombre qu'on peut utilisé, deplus si 
###     on aurais mis un nombre sans ""python aurais supprimé des 0
### 2. Pour le numero de téléphone j'aurais choisis le type str, donc omme un texte, pour eviter la supression des zéros inutile,
###     pour les notes c'est mieux le type int si on souhaite calculer les moyennes, il en va de même pour l'age 
###     des statistques par exemple


##      Application 1.3

fromage_de_chevre = 5.80
la_vente = 4 * fromage_de_chevre 
print(la_vente) 


prix_ht = 12
tva = 5.5/100
prix_ttc = prix_ht * (1 + tva)
print(prix_ttc)


bouteille_par_carton = 6
bouteille_totale = 50
carton_complet = bouteille_totale // bouteille_par_carton
le_reste = bouteille_totale % bouteille_par_carton
print(carton_complet)
print(le_reste)


magasin_1 = 377.50
magasin_2 = 279.10
magasin_3= 276.50
ca_moyen = (magasin_1 + magasin_2 +magasin_3) / 3
print(round(ca_moyen, 2))

### 1. Le symbole % sert à trouver le reste de la division, 
### 2. Oui j'ai mis des parenthèse, pour respecter la formule de la moyenne, c'est à dire calculer les élèments puis diviser
###     par le nombre délèments, en mathématique dans un calcule les multiplication et division se fong en premier pour eviter
###     que sa fausse le calcule il faut mettre des parenthèse.



##      Application 1.4

ca_riom = 279.10
objectif_riom = 300
print(ca_riom >= objectif_riom)
print(ca_riom!=0)
print( 2 * bouteille_par_carton == 12)
print( 12 % ( 2 * bouteille_par_carton ))

##      Application 1.5

quantite = 8
prix_unitaire = 5.80
categorie = "Crèmerie"
la_vente = quantite * prix_unitaire
grosse_vente = la_vente > 40
print (grosse_vente)

quantite_anormale = (quantite < 0) or (quantite > 100)
print(quantite_anormale)
print( categorie!= "Boisson")

### Dans ce cas de figure on met or par ce que le prix ne peut pas être à la fois inferieur à 0 et supérieur à 100

##      Exercice éclair

print(8 %2)
print(47 % 7)
print(3**5)
print(12+15+7 > 30)
print(25//5 >= 6)
print (4*5 ==20)
print (6+9 < 20-10)
print(10 > 5 and 2 < 3)
print( 2*3 > 5 or 20//4 < 6 )
print(4**2 != 8*2)


# ---Application 1.6---

magasin = "Issoire"
ca = 276.5
nb_ventes = 16
print(f"Magasin : {magasin}")
print(f"Chiffre d'affaires :{ca}")
montant_moyen_par_vente = ca / nb_ventes
print(f"Montant moyen par vente : {montant_moyen_par_vente:.2f}")

### Parce que dans les bilan comptable/compte de résulat, on concerve généralement 2 décimale

#   ---Application 1.7---

prix_ht = float(input("Quelle est le prix HT : "))
tva = 5.5/100
prix_ttc = prix_ht * (1+ tva)
print(f"Le prix TTC est de : {prix_ttc:.2f}")

quantite = input("Quelle est la quantité : ")
print(type(quantite))
la_vente = int(quantite) * prix_ttc
print (f"La vente correspond à : {la_vente:.2f}")


### 1. Le message afficher est "can't multiply sequence by non-int of type 'float'"il aurais fallut directement indiquer 
###     le type de la valeur dans le code, python ne peut pas multiplier un non entier a un nombre décimale.
### 2. Sa nous met un message d'erreur il aurais fallut mettre à la place float ou pour arrondir mettre " :.0f "pour 
###     arrondir à l'unité 
### 3. Input sert à poser une question à l'utilisateur, mais on peut mettre tout type de texte, comme de nombre si on indique
###     bien le type de ce qu'on veut mettre 

# ---Activité de fin de guide---

nom_du_produit = (input("Quelle est le nom du produit : "))
quantite =int(input("Quantité : "))
prix_unitaire = float(input("Prix unitaire : "))
le_montant_hors_remsie = quantite * prix_unitaire
print(f"Le montant hors remise est de : {le_montant_hors_remsie}")
remise = le_montant_hors_remsie >= 50
montant_final = le_montant_hors_remsie - le_montant_hors_remsie * 0.1 * remise
print(le_montant_hors_remsie >= 50)
print(f"À payer : {montant_final:.2f}")
ca = input("Le CA de la journée  : ")

### 1. Les entrées du coup ce sont les variables qu'on utilise, au quel on attribus des valeurs, le traitement 
###     c'est ce qu'on fais de ces variables, on met des condition avec les booleens, on met les formules ect... 
###     et la sortie correspond aux résulat du traitement
### 2. Les lignes qui m'ont demander plus de reflexion ce sont celle qui fallis convertir, au début c'est pas evident 
###     à comprendre 
### 3. Cela nous met un résulat négatif.


