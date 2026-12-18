###
# EXERCICIS (diccionaris)
###
"""
"""
# Exercici 1: Crear un diccionari
# Crea un diccionari anomenat estudiant amb les claus "nom", "edat" i "assignatures"
# (aquesta última, una llista amb tres assignatures). Imprimeix-lo.
estudiant = {"nom" : "Jordi", "edat" : 19, "assignatures" : ["calcul", "algebra", "circuits"]}
print(f"{estudiant}")
"""
# Exercici 2: Accedir i modificar
# Imprimeix la segona assignatura de l'estudiant i canvia'n l'edat a un valor nou.
print(estudiant["assignatures"][1])
estudiant["edat"] = 20
print(f"{estudiant}")
"""
# Exercici 3: Afegir i eliminar
# Afegeix la clau "grau" a l'estudiant i elimina després la clau "edat" amb del.
estudiant["grau"] = "Telecos"
del estudiant["edat"]
print(f"{estudiant}")
"""

# Exercici 4: Comprovar claus
# Comprova amb in si existeixen les claus "nom" i "email" i imprimeix el resultat.
if "nom" in estudiant and "email" in estudiant:
    print(f"{estudiant["email"]}")
    print(f"{estudiant["nom"]}")

# Exercici 5: Recórrer un diccionari
# Recorre el diccionari amb un bucle for i items() i imprimeix cada parella com "clau: valor".
for clau, valor in estudiant.items():
    print(f"{clau}: {valor}")
"""
# Exercici 6: Comptar paraules
# Donada la llista de paraules:
paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
# Crea un diccionari que indiqui quantes vegades apareix cada paraula.
sol = paraules.count("sol")
lluna = paraules.count("lluna")
estrella = paraules.count("estrella")
diccionari = {
    "sol": sol,
    "lluna": lluna,
    "estrella": estrella
}
print(f"{diccionari}")