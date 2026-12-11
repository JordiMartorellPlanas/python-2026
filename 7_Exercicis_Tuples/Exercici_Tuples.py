# 📝 Exercicis sobre tuples
"""
# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.
ciutats = ("Terrassa", "Barcelona", "Rubi", "Sabadell", "Manresa")
print("", ciutats[1])
print("", ciutats[-2])

# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.
tupla = (1,3,4,2,5,3,6,7,3,1,6,3,8)
tres = tupla.count(3)
print(f"El nombre 3 apareix {tres} cops")
"""
# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.
def ordenar(tupla):
    llista = list(tupla)
    llista.sort()
    tupla_o = tuple(llista)
    return tupla_o

tupla1 = (2,6,8,9,3,4,6,2,7,3,1,7,9,4,5,8,2,9,4)
print("La tupla ordenada: ", ordenar(tupla1))