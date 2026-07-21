#Script 2: Clasificador de lenguas

vocales = "aeiouáéíóúü"
lenguas = {
    "Español": {"familia": "Romance", "hablantes": 559000000, "tipo": "flexivo"},
    "Inglés": {"familia": "Germánica", "hablantes": 1363000000, "tipo": "aislante"},
    "Alemán": {"familia": "Germánica", "hablantes": 252000000, "tipo": "flexivo"},
    "Griego": {"familia": "Helénica", "hablantes": 50000000, "tipo": "flexivo"},
    "Ruso": {"familia": "Eslava", "hablantes": 144000000, "tipo": "flexivo"},
    "Japonés": {"familia": "Japónica", "hablantes": 147000000, "tipo": "aglutinante"},
    "Italiano": {"familia": "Romance", "hablantes": 110000000, "tipo": "flexivo"}
    }

#Clasificación por número de hablantes
print("Clasificación de lenguas por número de hablantes")
for lengua, datos in lenguas.items():
    hablantes = datos["hablantes"]
    if hablantes >= 500000000:
        categoría = "lengua mayoritaria global"
    elif hablantes >= 10000000:
        categoría = "lengua de amplio uso"
    elif hablantes >= 1000000:
        categoría = "lengua regional"
    else:
        categoría = "lengua en riesgo"
    print(f"{lengua}: {hablantes:,} hablantes -> {categoría}")

#Conteo por tipo morfológico
print(f"Conteo por tipo morfológico")
aislante = 0
flexivo = 0
aglutinante = 0
for lengua, datos in lenguas.items():
    tipo = datos["tipo"]
    if tipo == "aislante":
        aislante += 1
    elif tipo == "flexivo":
        flexivo +=1
    elif tipo == "aglutinante":
        aglutinante +=1
    else:
        pass
print(f"Aislante: {aislante}, Flexivo {flexivo}, Aglutinante {aglutinante}")
if aglutinante > flexivo and aislante:
    print("Tipo morfológico dominante en la muestra: aglutinante")
elif flexivo > aglutinante and aislante:
    print("Tipo morfológico dominante en la muestra: flexivo")
elif aislante > flexivo and aglutinante:
    print("Tipo morfológico dominante en la muestra: aislante")
else:
    print("Tipo morfológico sin identificar")

#Conteo de familias lingüísticas
print("Conteo de familias lingüísticas")
familias_contador = {}
for lengua, datos in lenguas.items():
    familia = datos["familia"]
    if familia in familias_contador:
        familias_contador[familia] += 1
    else:
        familias_contador[familia] = 1
for familia, cantidad in familias_contador.items():
    if cantidad > 1:
        print(f"{familia}: {cantidad} lenguas (familia representada varias veces)")
    else:
        print(f"{familia}: {cantidad} lengua")

#Detección de lenguas en riesgo
print("Detección de lenguas en riesgo")
lenguas_riesgo = []
for lengua, datos in lenguas.items():
    if datos["hablantes"] < 1000000:
        lenguas_riesgo.append(lengua)
if len(lenguas_riesgo) == 0:
    print("Ninguna lengua de la muestra está en riesgo")
elif len(lenguas_riesgo) == 1:
    print(f"Una lengua en riesgo detectada: {lenguas_riesgo[0]}")
else:
    print(f"Lenguas en riesgo detectadas: {lenguas_riesgo}")

#Búsqueda de lengua específica
print("Búsqueda de lengua específica")
lengua_buscada = "Japonés"
lista_lenguas = list(lenguas.keys())
índice = 0
encontrada = False
while índice < len(lista_lenguas) and not encontrada:
    if lista_lenguas[índice] == lengua_buscada:
        encontrada = True
    else:
        índice += 1
if encontrada:
    info = lenguas[lengua_buscada]
    print(f"{lengua_buscada}: familia {info['familia']}, tipo {info['tipo']}, {info['hablantes']:,} hablantes")
elif lengua_buscada == "":
    print("No se especificó ninguna lengua para buscar")
else:
    print(f"{lengua_buscada} no está en la base de datos")

#Promedio de hablantes
print("Promedio de hablantes")
suma_hablantes = 0
for datos in lenguas.values():
    suma_hablantes += datos["hablantes"]
promedio_hablantes = suma_hablantes / len(lenguas)
print(f"Promedio de hablantes por lengua: {promedio_hablantes:,.0f}")
if promedio_hablantes > 300000000:
    print("Promedio clasificado como: muy alto")
elif promedio_hablantes > 50000000:
    print("Promedio clasificado como: alto")
else:
    print("Promedio clasificado como: moderado")

print("Clasificación por longitud del nombre")
for lengua in lenguas:
    longitud = len(lengua)
    if longitud <= 6:
        print(f"{lengua}: nombre corto ({longitud} letras)")
    elif longitud <= 9:
        print(f"{lengua}: nombre medio ({longitud} letras)")
    else:
        print(f"{lengua}: nombre largo ({longitud} letras)")

#Conteo de vocales
print("Conteo de vocales en nombres de lenguas")
for lengua in lenguas:
    vocales_contadas = 0
    for letra in lengua:
        if letra.lower() in vocales:
            vocales_contadas += 1
        elif letra.isalpha():
            pass
        else:
            pass
    print(f"{lengua}: {vocales_contadas} vocal(es)")

#Lenguas aglutinantes
print("Lenguas aglutinantes comparadas con las demás")
lista_aglutinantes = []
for lengua, datos in lenguas.items():
    if datos["tipo"] == "aglutinante":
        lista_aglutinantes.append(lengua)
    if len(lista_aglutinantes) >= len(lenguas) / 2:
        print(f"La mayoría de las lenguas analizadas son aglutinantes: {lista_aglutinantes}")
    else:
        print(f"Las lenguas aglutinantes son minoría: {lista_aglutinantes}")

#Lenguas con más hablantes
print("Lenguas con más de 100 millones de hablantes")
lenguas_grandes = []
for lengua, datos in lenguas.items():
    if datos["hablantes"] > 100000000:
        lenguas_grandes.append(lengua)
print (f"Lenguas con más de 100 millones de hablantes: {lenguas_grandes}")
if len(lenguas_grandes) >= 3:
    print("Hay una fuerte presencia de lenguas globales en la muestra")
else:
    print("Pocas lenguas globales en la muestra")
print("Fin del análisis") 