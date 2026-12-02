from prueba_jerigonza_4 import jerigonza, traducir_texto


def test_amigo():
    assert jerigonza("Amigo") == "Apamipigopo"


def test_casa():
    assert jerigonza("Casa") == "Capasapa"


def test_hola():
    assert jerigonza("Hola") == "Hopolapa"


def test_nino():
    assert jerigonza("niño") == "nipiñopo"



def test_telefono():
    assert jerigonza("Teléfono") == "Tepelepefoponopo"


def test_computadora():
    assert jerigonza("computadora") == "compopuputapadoporapa"

def test_traducir_frase():
    assert traducir_texto("Hola, ¿cómo estás?") == "Hopolapa, ¿copomopo espetaspa?"

def test_traducir_con_numeros():
    assert traducir_texto("Tengo 59 años.") == "Tenpegopo 59 apañospo."

def test_traducir_varias_lineas():
    texto = "Hola.\nMañana continuaré."

    esperado = "Hopolapa.\nMapañapanapa conpotipinupuaparepe."

    assert traducir_texto(texto) == esperado

def test_texto_vacio():
    assert traducir_texto("") == ""

from prueba_jerigonza_4 import transformar_silabas


def test_silaba_sin_vocal():
    assert transformar_silabas(["br"]) == "br"