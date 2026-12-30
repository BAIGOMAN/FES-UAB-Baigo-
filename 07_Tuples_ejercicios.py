#ejercicios Tuplas

# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.
print("\nExercici 1:")

tulpa = ("Bcn","Zrg", "Gdl", "Blb", "Svl")
print(tulpa[1])
print(tulpa[-2])

# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.
print("\nExercici 2:")

tulpa_2 = (1 ,3, 5, 7, 3 ,65 , 2, 3,5, 6)
print("El numero 3 aparece un total de:",tulpa_2.count(3))

# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.
print("\nExercici 3:")

tupla = (1, 3, 5, 7, 3, 65, 2, 3, 5, 6)
llista = list(tupla)
llista.sort()
tupla = tuple(llista)
print("La tulpa ordenada es asi:", tupla)

