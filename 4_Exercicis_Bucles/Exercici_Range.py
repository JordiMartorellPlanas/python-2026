###
# EXERCICIS (range)
###
"""
# Exercici 1: Imprimir números de l'1 al 10
# Imprimeix els números de l'1 al 10 (inclosos) fent servir un bucle for i range().
for num in range(11):
    print(f"{num}")

# Exercici 2: Imprimir números senars de l'1 al 20
# Imprimeix tots els números senars entre 1 i 20 (inclosos) fent servir un bucle for i range().
for num in range(21):
    if(num % 2 == 1):
        print(f"{num}")

# Exercici 3: Imprimir múltiples de 5
# Imprimeix els múltiples de 5 des del 5 fins al 50 (inclosos) fent servir un bucle for i range().
for num in range(51):
    if(num % 5 == 0 and num != 0):
        print(f"{num}")


# Exercici 4: Imprimir números en ordre invers
# Imprimeix els números del 10 a l'1 (inclosos) en ordre invers fent servir un bucle for i range().
for num in range(10, 0, -1):
    print(f"{num}")

# Exercici 5: Suma de números en un rang
# Calcula la suma dels números de l'1 al 100 (inclosos) fent servir un bucle for i range().
suma =0
for num in range(101):
    suma += num
print(f"{suma}")
"""
# Exercici 6: Taula de multiplicar
# Demana a l'usuari que introdueixi un número.
# Imprimeix la taula de multiplicar d'aquest número (de l'1 al 10) fent servir un bucle for i range().
nombre = float(input("Introdueix un nombre: "))
for num in range(11):
    print(f"nombre*{num} = {num*nombre}")
    