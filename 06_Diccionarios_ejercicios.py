
# Exercici 1: Crear un diccionari
print("\nExercici 1:")
persona = {
    "nombre": "Baigo",
    "edad": 19,
    "aficiones": ["jugar","musica","comer"]
}
print(persona)

# Exercici 2: Accedir i modificar
print("\nExercici 2:")
print(persona["aficiones"][1])
persona["edad"]= 20
print(persona["edad"])

# Exercici 3: Afegir i eliminar // Afegeix la clau "grau" a l'estudiant i elimina després la clau "edat" amb del.
print("\nExercici 3:")
persona["grado"] = "Ing. Sist. Telecos"
del persona["edad"]
print(persona)

# Exercici 4: Comprovar claus
print("\nExercici 4:")
print("nombre" in persona)
print("emailin" in persona)

# Exercici 5: Recórrer un diccionari
print("\nExercici 5:")

print("items:")
print(persona.items())

# Exercici 6: Comptar paraules
# Donada la llista de paraules:
# Crea un diccionari que indiqui quantes vegades apareix cada paraula.
print("\nExercici 6:")

paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]

cuenta = {}

for paraula in paraules:
    if paraula in cuenta:
        cuenta[paraula] += 1
    else: 
        cuenta[paraula] = 1
print(cuenta)

