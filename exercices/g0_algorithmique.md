
## Application 0.1 - L'algorithme du quotidien
- Préparation du thé

1. Faire bouillire de l'eau 
2. Mettre les grains de thé vert dans la théiere 
3. Rincer le thé 3 fois 
4. Rajouter l'eau bouillante
5. Rincer les feuilles de menthe fraîche
6. Rajouter le sucre et les feuilles de menthe
7. Laisser bouillir quelques minutes 
 Servir !


 ## Application 0.2 - Repérer entrées, traitement, sorties

Entrée: Prix unitaire hors taxe; TVA: 5.5%
Traitement: Prix hors taxe multiplié par 1.055
Sortie: Prix TTC

Dans le tableau le prix n'est pas indiqué ht ou ttc, ce qui  peut faussé tout les indicateurs de performances.

## Application 0.3 - Écrire vos premiers pseudo-codes

DEBUT
    LIRE PrixHT
    LIRE TVA 
    PrixTTC -> PrixHT * (1+TVA)
    AFFICHER PrixTTC
FIN

DEBUT
    LIRE liste_montants
   nombregrosseventes <- 0
    POUR chaque PrixTTC DE liste_montants FAIRE
        SI PrixTTC > 20 ALORS
            nombregrosseventes <- + 1
        FIN SI
    FIN POUR
    AFFICHER nombregrosseventes
FIN

DEBUT
    LIRE liste_montants
    laventemax <- 0
    POUR chaque PrixTTC DE liste_montants FAIRE
        SI PrixTTC >= laventemax ALORS
         laventemax <- PrixTTC
        SINON laventemax > PrixTTC ALORS
            laventemax  <- laventemax
        FIN SI

    FIN POUR
    AFFICHER laventemax 


1. La valeur initialisé "maximum" corespond à 0. Si toutes les ventes étaients négatifs elles redeviendraient positif ("dans la partie sinon du pseudo-code")
2. Pour chaque algorithme j'ai utilisé les séquences, les variables et les conditions.

## 4. Dessiner un logigramme

DEBUT
    LIRE liste_montants
    LIRE lieu_livraison
    SI lacommande  >= 60 ALORS
        livraison <- 0
    SINON SI livraion = clermont ferrand ALORS
        livraison = 3
    SINON 
        livraison = 6.5
    FIN SI
FIN

![alt text](image-1.png)

## Application 0.5 - Faire la trace d'un algorithme

![alt text](image.png)


2. La valeur affichée est la fin de la boucle; 
    somme = 4
    compteur = 27
3. Si toutes les quantités valaient 0, la somme et la quantité final seraient nul,

## Validation 

###     Partie A - Vrai ou faux ?

1. Vrai, si les élèments de la liste ne s'arrête jamais.
2. Vrai, dans un logigramme une décision (réponse à une condition) se fais sous forme de rectangle
3. Faux, avant d'effectuer des requêtes, il faut bien indiqué les variables et les valeurs qu'on utilisé (LIRE...)

###     Partie B - Le magasin a-t-il atteint son objectif ?

DEBUT 
    LIRE PrixTTC-unitaire-semaine
    LIRE Quantité-vendu-semaine
    CA-semaine <- PrixTTC-unitaire-semaine * Quantité-vendu-semaine
FIN 

DEBUT 
    LIRE id_vente
    id
    Compteur -> 0
    Si   >
  
DEBUT 
    LIRE Objectif
    LIRE CA
    SI CA >= Objectif ALORS 
        CA <- Objectif_atteint
    SINON 
        

