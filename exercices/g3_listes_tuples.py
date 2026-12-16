# Guide 3 - Listes et tuples : ranger des séries de valeurs

# ---Application 3.1---

produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"]
quantites = [6, 2, 3, 8]
print(produits)
print(quantites)
print(len(produits))
print(len(quantites))

### Les crochets se sont comme des colonnes tableur, le sens de redaction ici est important, donc si on supprimer 
###     un élément sa decalerais toute les autres valeurs. 


# ---Application 3.2---

jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"]
ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6]

ca_mercredi = ca_journalier[3]
print(ca_mercredi)
print(ca_journalier[-3:])
print (f"{jours[-1]} : {ca_journalier[-1]}€")

### Oui, normalement jours[2] et ca_journalier[2] sont le même jour, ce sont des elements qui entre eux ne dependent pas
###   des autres si les valeurs on été rempli correctement dans le  dans le bon ordre. 
    

# ---Application 3.3---


rayon = ["Pommes", "Carottes", "Lentilles vertes"]
rayon.append("Miel de montagne")
rayon.insert(2,"Fromage de chèvre")

print ( rayon)
rayon.index("Carottes")

rayon[rayon.index("Carottes")] = "Carottes bio"

rayon.remove("Lentilles vertes")
produit_retire = rayon.pop(-1)
print(rayon)
print( produit_retire)




###  1. Au debut je m'etais trompé pour utilisé l'index j'avais directement mis la valeur de l'index (ici 1), 
###     en faite il faut tout faire en une seul ligne. Il en va de meme pour la consigne qui suit, il faut que j'attribu 
###     un j'attribu à une valeur ce que je veux comme ici le produit retirer 
###  2. Le terminal m'indique que la valeur n'est pas dans la liste, pour eviter on peut demander si le produit est
###     bien dans la liste 


# ---Application 3.4---

montants = [19.2, 4.2, 59.4, 33.6, 23.2, 7.5]

montants.sort()
print(montants)
montants_croissant = sorted(montants)
print(montants_croissant)


montants_decroissant = montants.sort(reverse=True)
print(montants[:3])
print(montants)


### Après le tri elle se retouve a l'index 2
###  1. L'erreur serais de nommer la copie le même nom que l'originale 


# ---Application 3.5---

quantites = [4, 2, 5, 2, 6, 2, 8, 1]

nombre_de_vente = len(quantites)
print(f"Le nombre de vente est de : {nombre_de_vente}")
total=sum(quantites)
print(f"La quantité totale est de : {total}")
moyenne = total / nombre_de_vente
print(f"La moyenne est de : {moyenne :.2f}")
min_quantites = min(quantites)
print(f"La plus petite quantite est de : {min_quantites}")
max_quantite = max(quantites)
print(f"La plus grosse quantite est de : {max_quantite}")
quantites.count(2)
print(f"Il y a {quantites.count(2)} ventes de 2 articles")
quantites.sort()
print(quantites)
valeur_1_mediane = quantites[int(len(quantites)/2 -1)]
valeur_2_mediane = quantites[int(len(quantites)/2 +1 -1 )]
mediane =  (valeur_1_mediane + valeur_2_mediane)/2
print(f"La mediane est de {mediane}")

### 1. Le resulat est assez proche cepedant si on rajoute une vente exeptionnelle de 60 ce qui va le plus bouger est la moyenne. Mais elle ne sera plus vraiment reprensentative c'est une vente assez disproportionner 
###     En revanche la moyenne sera de 4 
###  2. Une vente habituel qui pourrais reprensenter la moyenne contrairement au vente exeptionnel qui depasse largement les quantites de bases


# ---Application 3.6---

arrivage_lundi = ["Pommes", "Carottes"] 
arrivage_mardi = ["Miel de montagne", "Pommes"]
arrivage_lundi_mardi = arrivage_lundi + arrivage_mardi
print(", ".join(arrivage_lundi_mardi))
arrivage_lundi_mardi.count("Pommes")
print(f"Dans les arrivages Pommes apparait {arrivage_lundi_mardi.count("Pommes")} fois.")


# ---Application 3.7---

magasin = ("Issoire", "63500", 2019)
nom , code_postal, annee_d_ouverture = magasin
print(f"Le magasin de {ville} dans le {code_postal} a été ouvert en {annee_d_ouverture}")
annee_d_ouverture = 2023
print(f"Le magasin de {nom} dans le {code_postal} a été ouvert en {annee_d_ouverture}")

scores_satisfaction = (4, 5, 3, 4, 5, 4, 2)
print (scores_satisfaction.count(4))
print(scores_satisfaction.index(5))
moyenne = float(sum(scores_satisfaction) / len(scores_satisfaction))
print (moyenne)

### J'ai donner au nom un autre nom de variable en rajoutant dans le deballage, sa m'a affaicher " Le magasin de ('Issoire', '63500', 2019) dans le 63500 a été ouvert en 2023"

# ---Activité fin de guide---

semaine_1 = (62.5, 48.0, 71.2, 55.9, 80.3, 59.6)
semaine_2 = (58.4, 52.1, 69.8, 61.0, 91.7, 64.2)
jours = ("lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi")
ca_semaine_1 = sum(semaine_1)
ca_semaine_2 = sum(semaine_2)
print(f"Le chiffre d'affaires total de la semaine 1 est de {ca_semaine_1}€ et celui de la semaine 2 est de {ca_semaine_2}€. ")
taux_d_evolution = (ca_semaine_2 - ca_semaine_1)/ca_semaine_1
print(f"Le taux d'évolution du magasin sur ces 2 semaines est de {taux_d_evolution:.1%}")

meilleur_ca_s2 = max(semaine_2)
position = semaine_2.index(meilleur_ca_s2)
print (position )

print(jours[4])
print(f" Le meilleur chiffre d'affaire de la journée a été de:  {meilleur_ca_s2}€ fais le {jours [4]}.")

analyse = list(semaine_2)
analyse[3] = 66.0
print(analyse)

analyse.append(35.5)
print(analyse)

minimum_s2 = min(analyse)
analyse.remove(minimum_s2)
print(analyse)
moyenne = float(sum(analyse)/len(analyse) /len(analyse))
print(moyenne)

analyse.sort()
analyse.sort(reverse=True)
print(analyse[:3])

jours_semaine = list(jours)
print("-".join(jours_semaine))

### 1. Parce que on ne peut pas modifier un tuple j'ai du creer une copie de la semaine pour la modifier 
###     Parfois les données sont tellemnt importante qu'on ne peut pas se permettre de les modifier.
### 2. Sa peut etre justifier lorsque cette petite valeur est disproportionner au autres valeurs. 