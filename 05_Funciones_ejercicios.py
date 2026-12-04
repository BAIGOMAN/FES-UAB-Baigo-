"""
# Exercici 1: Funció de salutació
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.
print("\nExercici 1:")
def saludar_a(nom,salutacio="Hola"):
    print(f"{salutacio} {nom}")

saludar_a("Mireia")
saludar_a("Mireia, Bon dia\n")

# Exercici 2: Parell o senar
# Crea una funció es_parell(numero) que retorni True si el número és parell i False si no ho és.

def es_parell(num):
    return num % 2 == 0

print(es_parell(9))
print(es_parell(8))

# Exercici 3: Mitjana d'una llista
print("\nExercici 3:")

def mitjana(nums):
    num=0
    suma = 0
    for num in nums:
        suma+=num
    return suma/len(nums)

print(mitjana([1,2,3,3,4,5]))

# Exercici 4: Suma amb *args
print("\nExercici 4:")

def sumar(*args): 
    suma=0
    for num in args:
        suma+=num
    return suma

print(sumar(1, 2))
print(sumar(1, 2, 3, 4, 5))
print(sumar(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))
"""