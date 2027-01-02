# EXERCICIS (mòduls)
# Resol cada exercici en aquest fitxer amb els mòduls auxiliars facilitats.
# Executa des de l'arrel: python 08_moduls/01_moduls_exercicis.py
import conversions as conv
import sensors as sens
# Exercici 1 - Bàsic. Magnitud d'una mesura
# Importa math amb l'àlies matematiques. Calcula el mòdul d'un vector de
# components x i y amb sqrt(x * x + y * y).
# Entrada: x = 3.0, y = 4.0. Sortida esperada: 5.0.
# Cas límit: x = 0.0, y = 0.0 ha de donar 0.0.
x = 3.0
y = 4.0
temperatures = [-10.0, 0.0, 25.0]
tensions_mv = [0, 3300, 5000]
# TODO: escriu les importacions i els càlculs.

import math as matematiques

def main():
    print("Exercici 1")
    print("modulo del verctor:", matematiques.sqrt(x * x + y * y))
    print("modulo del verctor:", matematiques.sqrt(0.0 * 0.0 + 0.0 * 0.0))

    print("Exercici 2")
    temperatures_k = []
    tensions_v = []
    for temperatura in temperatures:
        temperatures_k.append(conv.celsius_a_kelvin(temperatura))
    for tensio in tensions_mv:
        tensions_v.append(conv.milivolts_a_volts(tensio))
    print(temperatures_k)  
    print(tensions_v)

    print("Exercici 3")
    dades = {"T1": [20.0, 22.0], "T2": [18.0], "T3": []}
    mitjanes = {}
    for dada in dades:
        mitjanes[dada] = sens.mitjana(dades[dada])

    print(mitjanes)

    if __name__ == "__main__":
        main()
