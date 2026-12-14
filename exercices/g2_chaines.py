## Guide 2 - Les chaînes de caractères : lire et nettoyer du texte

# ---Application 2.1---


produit = "Fromage de chèvre"
print(produit[0])
print(produit[-1])
print(produit[8])

### Non, normalement il est censé afficher "e" si on prend en compte le 0. 
### En vérifiant les espaces son compter dans le nombre de caractère en mettant l'index 7 le terminal 
###   m'a afficher l'espace 


# ---Application 2.2---

code_vente = "CLE-2026-02-04-V021"
magasin = code_vente [0:3]
date = code_vente [4:-5]
numero_de_vente = code_vente [-4:]
mois = code_vente [9:11]
print(magasin)
print (date)
print (numero_de_vente)
print (mois)

### 1. C'est pratique dans le sens ou on ne peut pas oublier de caractère 
###     fin-debut pourrais faire réference à une boucle ?
### 2. Si le code magasin avais 4 lettre dans ce cas là il faudrais modifier les slicing.

# ---Application 2.3---

libelle = "Jus de pomme bio 1L"
print(len(libelle))
print ("bio" in libelle)
print ("Bio" in libelle)
print (libelle.endswith("1L"))
print (libelle.startswith("Jus"))

# ---Application 2.4---


m1 = "ISSOIRE"
m2 = " issoire"
m3 = "Issoire  "
print(m1 == m2)
magasin_1 = m1.strip().capitalize()
magasin_2 = m2.strip().capitalize()
magasin_3 = m3.capitalize().strip()
print(m1)
print(m2)
print(m3)

print(f"[{m1}] devient [{magasin_1}]")
print(f"[{m2}] devient [{magasin_2}]")
print(f"[{m3}] devient [{magasin_3}]")

###   1. Le resulat est le même parce que ce ne  sont pas des methodes de nettoyage qui s'affecte l'une de l'autre
###         ce sont 2 methodes totalement differentes du coup le sens n'imapct pas la variable.
###   2. Capitalize c'est juste pour mettre la première lettre en majuscule, comme en debut de phrase ou pour un 
###        prenom par exemple tant dis que title c'est pour les grand titre.


# ---Application 2.5---

prix_brut = "9,90"
print(str(prix_brut))

###  Le prix brut et rediger sous forme de texte donc soit onlaisse float et dans ce cas là on enlève les guillemet 
###   sa devient un nombre qu'on peu calculer soit on remplace float par str et on laisse les guillemets.

# ---Application 2.6---

date_vente = "2026-02-04"
morceau = date_vente.split ("-")
print( morceau[0])
print( morceau[1])
print( morceau[2])
print(f"{morceau[2]}/{morceau[1]}/{morceau[0]}")

###  Le split c'est mieux que le slicing parce que le slicing c'est caractère par caractère alors que là c'est 
###     un groupe de caractère c'est plus rapide 

# ---Activité de fin de guide ---


ligne = "V047;  riom ;  JUS DE POMME ;8;3,50"
decoupe = ligne.split(";")
id_vente = decoupe[0]
magasin = decoupe[1]
produit = decoupe[2]
quantite = decoupe[3]
prix_unitaire = decoupe[4]

magasin = magasin.strip().capitalize()
produit = produit.split()
prix_unitaire = prix_unitaire.replace(",", ".")
la_vente = int(quantite) * float(prix_unitaire) 
print(la_vente)
print(ligne.startswith("V"))
print(f"Vente {id_vente}|{magasin}| {quantite} * {prix_unitaire}= {la_vente}")
print (f"Identifiant valide : {libelle.startswith("Jus")} ")


###  1. J'ai fais 1 à 2 modification par éléments. Elle étaient toute visible à l'oiel nu exepter la virgule 
###         dans le prix unitaire 
####  2. Les boucles, un automatisme faciliterais le nettoyage 

