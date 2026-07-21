#Script 1: Analizador lingüístico de palabras y oraciones

#Banco de información
vocales = "aeiouáéíóúü"
palabras_categoría = {
    "río": "sustantivo",
    "correr": "verbo",
    "rápido": "adjetivo",
    "canción": "sustantivo",
    "cantar": "verbo",
    "hermoso": "adjetivo",
    "sol": "sustantivo",
    "brillar": "verbo",
    "azul": "adjetivo",
    "montaña": "sustantivo",
}

oraciones = [
    "La montaña es de un hermoso color verde.",
    "El sol es una estrella.",
    "La sensación de frío aumenta conforme sube la altura.",
    "Hay un dicho que dice: si el río suena, es porque piedras lleva.",
    "La acción de cantar involucra el uso de cuerdas vocales.",
]

#Clasificación de palabras por longitud
print("Clasificación de palabras por longitud")
for palabra in palabras_categoría:
    longitud = len(palabra)
    if longitud <= 3:
        tipo_longitud = "corta"
    elif longitud <= 6:
        tipo_longitud = "media"
    else:
        tipo_longitud = "larga"
    print(f"{palabra}: {longitud} letras -> palabra {tipo_longitud}")

#Conteo de categorías gramaticales
print("Conteo de categorías gramaticales")
sustantivos = 0
verbos = 0
adjetivos = 0
otras = 0
for palabra, categoria in palabras_categoría.items():
    if categoria == "sustantivo":
         sustantivos += 1
    elif categoria == "verbo":
        verbos += 1
    elif categoria == "adjetivo":
         adjetivos +=1
    else:
        otras +=1
print(f"Sustantivos: {sustantivos}, Verbos: {verbos}, Adjetivos: {adjetivos}, Otras: {otras}")
if sustantivos > verbos and sustantivos > adjetivos:
    print("Categoría dominante: sustantivos")
elif verbos > sustantivos and verbos > adjetivos:
    print("Categoría dominante: verbos")
elif adjetivos > sustantivos and adjetivos > verbos:
    print("Categoría dominante: adjetivos")
else:
    print("No hay una categoría claramente dominante")

#Conteo de vocales y consonantes
print("Conteo de vocales y consonantes")
for palabra in palabras_categoría:
    total_vocales = 0
    total_consonantes = 0
    for letra in palabra:
        if letra.lower() in vocales:
            total_vocales += 1
        elif letra.isalpha():
            total_consonantes += 1
        else:
            pass
    print(f"{palabra}: {total_vocales} vocales, {total_consonantes} consonantes")

#Detección de palíndromos
print("Detección de palíndromos")
palabras_prueba = ["reconocer", "río", "oso", "canción", "ala", "somos"]
for palabra in palabras_prueba:
    palabra_normalizada = palabra.lower()
    if palabra_normalizada == palabra_normalizada [::-1]:
        print(f"{palabra}: es palíndromo")
    elif len(palabra_normalizada) == 1: 
        print(f"{palabra}: letra única, trivialmente palíndromo")
    else:
        print(f"{palabra}: no es palíndromo")


#Longitud de oraciones
print("Análisis de longitud de oraciones")
for oración in oraciones:
    palabras_oración = oración.split()
    num_palabras = len(palabras_oración)
    if num_palabras <= 4:
        longitud_oración = "oración corta"
    elif num_palabras <= 7:
        longitud_oración <= "oración media"
    else:
        longitud_oración = "oración larga"
    print(f"'{oración}' -> {num_palabras} palabras, {longitud_oración}")

#Búsqueda de términos lingüísticos
print("Búsqueda de términos lingüísticos en corpus")
términos_clave = ["fonética", "sintaxis", "semántica", "morfología"]
for término in términos_clave:
    encontrado = False
    for oración in oraciones:
        if término in oración.lower():
            encontrado = True
    if encontrado:
        print(f"El término '{término}' sí aparece en el corpus.")
    else:
                print(f"El término '{término}' no aparece en el corpus.")

#Búsqueda de palabras específicas
print("Búsqueda de palabras específicas")
palabra_buscada = "cantar"
lista_palabras = list(palabras_categoría.keys())
índice = 0
encontrada = False
while índice < len(lista_palabras) and not encontrada:
    if lista_palabras[índice] == palabra_buscada:
        encontrada = True
    else:
        índice += 1
if encontrada:
    print(f"'{palabra_buscada}' encontrada en la posición {índice}, categoría {palabras_categoría[palabra_buscada]}")
elif palabra_buscada == "":
    print("No se especificó ninguna palabra para buscar")
else:
    print(f"'{palabra_buscada}' no está en el vocabulario analizado")                                


#Promedio de longitud del vocabulario
print("Promedio de longitud del vocabulario")
suma_longitudes = 0
for palabra in palabras_categoría:
    suma_longitudes += len(palabra)
promedio_longitud = suma_longitudes / len(palabras_categoría)
print(f"Longitud promedio de las palabras: {promedio_longitud:.2f}")

if promedio_longitud > 6:
    print("Vocabulario clasificado como: complejo")
elif promedio_longitud > 4:
    print("Vocabulario clasificado como: intermedio")
else:
    print("Vocabulario clasificado como: simple")


#Clasificación de palabras por su última letra
print("Clasificación por terminación (vocal o consonante)")
terminan_vocal = []
terminan_consonante = []
for palabra in palabras_categoría:
    última_letra = palabra[-1].lower()
    if última_letra in vocales:
        terminan_vocal.append(palabra)
    elif última_letra.isalpha():
        terminan_consonante.append(palabra)
    else:
        pass

print(f"Terminan en vocal:{terminan_vocal}")
print(f"Terminan en consonante: {terminan_consonante}")

#Total de palabras
print("Total de palabras en el corpus")
total_palabras_corpus = 0
for oración in oraciones:
    total_palabras_corpus += len(oración.split())

print(f"Total de palabras en el corpus: {total_palabras_corpus}")
if total_palabras_corpus > 25:
    print("Corpus extenso.")
else:
    print("Corpus breve.")

#Palabras con "r"
print("Palabras que contienen la letra 'r'")
palabras_con_r = []
for palabra in palabras_categoría:
    if "r" in palabra.lower():
        palabras_con_r.append(palabra)
print(f"Palabras con 'r': {palabras_con_r}")
print(f"Fin del análisis")

