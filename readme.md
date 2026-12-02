# Traductor de Jerigonza en Python

Un pequeño proyecto desarrollado en Python que convierte palabras y frases del español al lenguaje de la jerigonza (también conocido como jeringoza).

El proyecto fue desarrollado como ejercicio práctico para aprender Python, procesamiento de texto, modularización y pruebas automatizadas.

## ¿Cómo funciona?

El traductor separa las palabras en sílabas y agrega una `p` seguida de la vocal correspondiente después de cada sílaba.

**Ejemplos:**

| Español | Jerigonza |
|---|---|
| Hola | Hopolapa |
| Casa | Capasapa |
| Amigo | Apamipigopo |
| Gato | Gapatopo |
| Niño | Nipiñopo |

También permite traducir frases completas, conservando espacios, signos de puntuación, números y saltos de línea.

## Características

- Traducción de palabras y frases completas.
- Separación automática de sílabas.
- Conservación de signos de puntuación y números.
- Conservación de la letra ñ.
- Eliminación de tildes en el resultado.
- Respeto de mayúsculas iniciales.
- Pruebas automatizadas con pytest.
- Medición de cobertura del código con pytest-cov.

## Tecnologías utilizadas

- Python 3.13
- Silabeador
- pytest
- pytest-cov
- Visual Studio Code

## Instalación

Clona el repositorio:

```bash
git clone URL_DEL_REPOSITORIO
```

Entra en la carpeta del proyecto:

```bash
cd nombre-del-repositorio
```

Instala las dependencias:

```bash
python -m pip install silabeador pytest pytest-cov
```

## Ejecución

Ejecuta el programa principal:

```bash
python prueba_jerigonza_4.py
```

## Pruebas automatizadas

Para ejecutar las pruebas:

```bash
python -m pytest -v
```

Para medir la cobertura del código:

```bash
python -m pytest --cov=prueba_jerigonza_4 --cov-report=term-missing
```

**Estado actual:** 11 pruebas automatizadas aprobadas y 95 % de cobertura de código.

## Objetivo del proyecto

Este proyecto forma parte de mi proceso de aprendizaje de Python y desarrollo de software. Mi objetivo es fortalecer mis conocimientos mediante proyectos prácticos, aplicando buenas prácticas de programación y herramientas utilizadas en proyectos reales.

---

Desarrollado como proyecto de aprendizaje de Python.