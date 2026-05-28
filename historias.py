# Juego de historias locas.

organización = "el Toci"

print("Aprende a programar con " + organización + ".")
print("Aprende a programar con {}".format(organización) + ".")
# Opción f-Strings.
print(f"Aprende a programar con {organización}.")

# Definir variables para la historia.
adjetivo = input("Adjetivo: ")
verbo1= input("Verbo: ")
verbo2 = input("Verbo: ")
verbo3 = input("Verbo: ")
sustantivo_plural = input("Sustantivo (plural): ")

madlib = f"¡Programar es muy {adjetivo}! ¡Me encanta {verbo1} con {organización}! Siempre me emociona porque me gusta {verbo2} problemas. ¡Aprende a {verbo3} con {organización} y alcanza tus {sustantivo_plural}!"

print(madlib)