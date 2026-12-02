
import unicodedata

import silabeador

import re


def separar_silabas(palabra):
    return silabeador.syllabify(palabra.lower())


def quitar_tildes(texto):
    texto = texto.replace("ñ", "\0").replace("Ñ", "\1")

    texto_normalizado = unicodedata.normalize("NFD", texto)

    texto_sin_tildes = "".join(
        caracter
        for caracter in texto_normalizado
        if unicodedata.category(caracter) != "Mn"
    )

    return texto_sin_tildes.replace("\0", "ñ").replace("\1", "Ñ")



def transformar_silabas(silabas):
    resultado = ""

    for silaba in silabas:
        vocal = ""

        for letra in silaba:
            if letra.lower() in "aeiouáéíóúü":
                vocal = letra.lower()

        # Añadir la sílaba y su código
        if vocal:
            resultado += silaba.lower() + "p" + vocal
        else:
            resultado += silaba.lower()

    return quitar_tildes(resultado)


def normalizar_mayusculas(original, resultado):
    resultado = resultado.lower()

    if original and original[0].isupper():
        resultado = resultado.capitalize()

    return resultado

def jerigonza(palabra):
    silabas = separar_silabas(palabra)
    resultado = transformar_silabas(silabas)
    return normalizar_mayusculas(palabra, resultado)


def traducir_texto(texto):
    palabras = re.split(r'(\W+)', texto)

    resultado = ""

    for elemento in palabras:
        if elemento.isalpha():
            resultado += jerigonza(elemento)
        else:
            resultado += elemento

    return resultado

# Pruebas

if __name__ == "__main__":
    frase = "Hola, ¿cómo estás?"
    print(traducir_texto(frase))

'''
frases = [
    "Hola, ¿cómo estás?",
    "Mi nombre es Carlos.",
    "Me gusta programar en Python.",
    "El niño juega con su perro.",
    "¡Qué bonita está la casa!",
    "Estoy aprendiendo Python.\nMañana continuaré.",
     "",
    "Tengo 59 años y 2 computadoras."
]

for frase in frases:
    print("\nOriginal:", frase)
    print("Jerigonza:", traducir_texto(frase))
'''