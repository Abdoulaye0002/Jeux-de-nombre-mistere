#Algorithme: Jeu de nombre mistère

import sys
import random #IMPORTATION DES MODULE NECESSAIRE

print("***✨ Le Jeu du Nombre Mistère ✨***")
nombre_mistère = random.randint(1, 101) #Création et Convertion du nombre mistère
nombre_essai = 5 #Definition du nombre d'essai


# Exemple d'utilisation
while nombre_essai >= 1:
        print(f"Il vous reste {nombre_essai} essais")
        choix = int(input("Devinez le nombre :-: "))
        if choix < nombre_mistère:
            print(f"Le nombre mistère est grand que {choix}")
        elif choix > nombre_mistère:
            print(f"Le nombre mistère est plus petit que {choix}")
        
        elif choix == nombre_mistère: # Message de félicitation
            print(f"👍 ||| Bravo! Le Monbres mistère est bien {nombre_mistère} \n Vous avez trouve le nombre mistère en {6 - nombre_essai} essais")
           
            sys.exit() # Sortie du script
        else:
             continue
            
        nombre_essai -=1        
print(f"Dommage! Le nombre mistère etait:{ nombre_mistère} ")

#A~"T