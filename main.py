'''c = 0
compteur = 0
while compteur <=10:
   print(compteur)
   compteur = compteur + 2'''
#--------------------------------
''' compteur = 5
while compteur >= -5:
    print(compteur)
    compteur = compteur -1 '''
#----------------------------------
'''s = 0
x = 0
while x < 5 :
    a = input("entrer les nombres :")
    a = int(a)
    s = s + a
    x = x +1
print("la somme est ",s)'''
#------------------------------------
'''s = 0
i = 0
for i in range(5):
    a = int(input("entre un numbre : "))
    s = s + a
print("la somme est ",s)'''
#--------------------------------------
'''tableau = []
condition =int(input("entrer un nombre : "))
while condition != 0:
    tableau.append(condition) # on ajoute le nombre entré par l'utilisateur dans le tableau
    condition = int(input("entrer un nombre : ")) # on ajoute se ligne pour que le programme continue à demander des nombres jusqu'à ce que l'utilisateur entre 0.


maximum = tableau[0]
moyenne = tableau[0]
for i in range(len(tableau)): # len() longueur du tableau
    if tableau[i] > maximum:
        maximum = tableau[i]
    if tableau[i] < moyenne:
        moyenne = tableau[i]
print("Le maximum est :", maximum,"index :",tableau.index(maximum)) # on affiche le maximum et son index dans le avec la function index() en python
print("la somme est ",sum(tableau))
print("la moyenne est ",moyenne ,"index :",tableau.index(moyenne)) # on affiche la moyenne et son index dans le avec la function index() en python'''
''''somme = 0

for i in range(1,3):
   nombre = int(input("entrer le nombre "))
   somme = somme + nombre
print("la somme est ",somme)

#for i in range(1, n+1):
   # print(i)'''

''' def n():
    for x in range(1,15):
        for y in range(1,x+1):
            print("*",end='')
        print(x)
for j in range(1,5):
    print(n())
# tu cherche un solution
nams= ["soufain","ali","hiba","maina"]
nom = str(input("entrer your name :"))
nams.append(nom)
for i in range(0,len(nams)):
    print(nams[i])
print(nams)

a = "najmi"
n = len(a)
print(n) '''
#------------------------------------------------------
import json

etudiant = {
    "nom": "Ahmed",
    "age": 21
}

texte = json.dumps(etudiant)

print(texte)
print(etudiant)
