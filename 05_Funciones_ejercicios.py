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

# Exercici 5: Taula de multiplicar
print("\nExercici 5:")
def taula_multiplicar(num):
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")

taula_multiplicar(5)

# Exercici 6: Informació amb **kwargs
print("\nExercici 6:")
def mostrar_perfil(**kwargs):
  for clau, valor in kwargs.items():
    print(f"{clau}: {valor}")
mostrar_perfil(nom="Baigo", edat=19, grau="Enginyeria de Sistemes de Telecomunicació")

# Exercici 7: Reconvertir exercicis anteriors
print("\nExercici 7:")
def factorial(n):
  resultat = 1
  comptador = 1
  while comptador <= n:
    resultat *= comptador
    comptador += 1
  return resultat

def maxim(numeros):
  valor_maxim = numeros[0]
  for numero in numeros:
    if numero > valor_maxim:
      valor_maxim = numero
  return valor_maxim

print(f"El factorial de 5 és {factorial(5)}")  
print(f"El màxim és {maxim([15, 5, 25, 10, 20])}")  

# Exercici 8: Comptar vocals
print("\nExercici 8:")
def contar_vocals(frase):
    vocals = "aeiouAEIOU"
    contador = 0
    for lletra in frase.lower():
        if lletra in vocals:
            contador += 1
    return contador

print(contar_vocals("Hola, com estas?")) #los accentos no los cuenta como vocales

# Exercici 9: Retorn múltiple (mínim i màxim)
print("\nExercici 9:")
def min_max(nums):
    min=nums[0]
    max=nums[0]
    for numbers in nums[1:]:
        if numbers<min:
            min=numbers
        if numbers>max:
            max=numbers
    return  min, max

min, max=min_max([3,5,45,7,4,1])
print(f"El mínim és {min} i el màxim és {max}")

# Exercici 10: Palíndrom
print("\nExercici 10:")
def es_palindrome(texto):
    texto=texto.lower()
    if texto[::] == texto[::-1]:
        palindrome = True
    else:
        palindrome = False
    return palindrome

print(es_palindrome("rAdar"))
print(es_palindrome("alas"))
"""