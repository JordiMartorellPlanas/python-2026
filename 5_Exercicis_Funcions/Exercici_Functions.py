###
# EXERCICIS (funcions)
###
"""
# Exercici 1: Funció de salutació
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.
def saludar_a(nom, salutacio="Hola"):
    print(f"{salutacio} {nom}")

saludar_a("Jordi", )

# Exercici 2: Parell o senar
# Crea una funció es_parell(numero) que retorni True si el número és parell i False si no ho és.
def es_parell(numero):
    parell = False
    if(numero % 2 == 0):
        parell = True
    return parell

print(f"{es_parell(5)}")


# Exercici 3: Mitjana d'una llista
# Crea una funció mitjana(numeros) que rebi una llista de números i en retorni la mitjana.
# Fes servir un bucle for.
numeros = [2,4,5,7,9,1,3,6]
def mitjana(numeros):
    total = 0
    for idx,num in enumerate(numeros):
        total += num
        nombre_total = idx+1
    return total/nombre_total
print(f"La mitjana es: {mitjana(numeros)}")

# Exercici 4: Suma amb *args
# Crea una funció sumar_tot(*args) que retorni la suma de tots els números rebuts.
# Prova-la amb 2, 5 i 10 arguments.
def sumar_tot(*args):
    suma = 0
    for num in args:
        suma += num
    print(f"La suma es: {suma}")
sumar_tot(2, 3, 5, 7, 9, 4, 7, 2, 10, 5)

# Exercici 5: Taula de multiplicar
# Crea una funció taula_multiplicar(numero, limit=10) que imprimeixi la taula de multiplicar
# del número fins al límit indicat, fent servir range().
def taula_multiplicar(numero, limit=10):
    for num in range(limit):
        print(f"{num}*{numero} = {num*numero}")
taula_multiplicar(3,)



# Exercici 6: Informació amb **kwargs
# Crea una funció mostrar_perfil(**kwargs) que imprimeixi cada parella clau: valor.
# Crida-la amb les dades d'un estudiant (nom, edat, grau).
def mostrar_perfil(**kwargs):
    for clau, valor in kwargs.items():
        print(f"{clau}: {valor}")
mostrar_perfil(nom = "Jordi", edat = 19, curs = "2n")

# Exercici 7: Reconvertir exercicis anteriors
# Torna a l'exercici del factorial (while) i del màxim d'una llista (for)
# i converteix-los en funcions que retornin el resultat.
def funcio_maxim(llista):
    maxim = llista[0]
    for num in llista:
        if(num > maxim):
            maxim = num
    print(f"El maxim es {maxim}")

def funcio_factorial(nombre):
    factorial = 1
    for num in range(nombre+1):
        if(num == 0):
            continue
        factorial *= num
    print(f"El factorial es de {factorial}")

funcio_maxim([1,2,4,9,16,4,6,12,])
funcio_factorial(5)



# Exercici 8: Comptar vocals
# Crea una funció comptar_vocals(text) que rebi una cadena de text i retorni quantes vocals
# (a, e, i, o, u) conté. Ha de funcionar tant amb majúscules com amb minúscules.
def comptar_vocals(text):
    vocals = 0
    for lletra in text.lower():
        if(lletra == "a" or lletra == "e" or lletra == "i" or lletra == "o" or lletra == "u"):
            vocals += 1
    print(f"Hi han {vocals} vocals")
comptar_vocals("Hola hem dic Jordi i tinc 19 anys")


# Exercici 9: Retorn múltiple (mínim i màxim)
# Crea una funció minim_i_maxim(numeros) que rebi una llista de números i retorni tant el valor
# mínim com el valor màxim alhora. Desempaqueta el resultat en dues variables.
nombres = [1,3,2,9,6,4,2]

def minim_i_maxim(numeros):
    minim = numeros[0]
    maxim = numeros[0]
    for num in numeros:
        if(num <= minim):
            minim = num
        elif(num >= maxim):
            maxim = num
    llista = [maxim, minim]
    return llista
print(f"El maxim es {minim_i_maxim(nombres)[0]} ")
print(f"El minim es {minim_i_maxim(nombres)[1]} ")

"""
# Exercici 10: Palíndrom
# Crea una funció es_palindrom(text) que retorni True si una paraula es llegeix igual d'esquerra a dreta
# que de dreta a esquerra (ignorant majúscules i minúscules), i False en cas contrari.
paraula = "alola"

def es_palindrom(text):
    text_girat = text[::-1]
    if(text == text_girat):
        valor = True
    else:
        valor = False
    return valor
print(f"El valor es {es_palindrom(paraula)}")

    