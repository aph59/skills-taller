---
name: textos-libres-para-clase
description: "Use when buscando textos libres para clase de español."
version: 1.0.0
author: Hermes + Angel Pons
license: MIT
platforms: [linux]
metadata:
  hermes:
    tags: [ele, dominio-publico, textos, lectura, voluntariado]
    related_skills: [clase-espanol-cero, pdf-catala-textes, anatomia-editorial, pdf]
---

# Textos libres de derechos para clase

Localizar cuentos, novelas, ensayos y poemas que se puedan leer, imprimir y
repartir en una sesión de español con adultos, sin pagar derechos ni pedir
permiso. Sirve para cualquier nivel: el nivel se decide después, con el texto
delante.

## When to Use

- Hay que buscar un texto para leer en clase y no se quiere depender de fotocopias
  de libro ajeno.
- Se duda si una obra está libre o no, o si la traducción lo está.
- Hay que adaptar un texto largo a una sesión de 60–75 minutos.

## Dónde buscar (por orden de utilidad)

| Fuente | Qué tiene | Cómo se usa |
|---|---|---|
| **Wikisource en español** | Miles de cuentos, poemas y ensayos, con texto revisado | API de MediaWiki; ver `scripts/buscar_texto.py` |
| **Project Gutenberg** | Clásicos en TXT, HTML y EPUB | `gutendex.com` para buscar; descarga directa |
| **Biblioteca Virtual Miguel de Cervantes** | Literatura hispánica, ediciones y facsímiles | PDF/HTML; ojo con prólogos modernos |
| **Biblioteca Digital Hispánica (BNE)** | Escaneos de ediciones antiguas | PDF; sirve para cotejar, no para copiar y pegar |
| **Standard Ebooks** | Modelo técnico de maquetación (inglés) | Referencia de composición, no de textos en español |
| **Archive.org** | Fondo enorme, calidad desigual | Último recurso; comprobar el OCR |

## ¿Está libre? La regla que importa (España)

- **80 años** desde la muerte para autores fallecidos **antes del 7 de diciembre
  de 1987**.
- **70 años** para los fallecidos después de esa fecha.
- Cuenta desde el **1 de enero del año siguiente** a la muerte.

Ejemplos que se usan mucho en clase: Bécquer (†1870) libre; Galdós (†1920) libre;
Unamuno (†1936) libre desde 2017; Quiroga (†1937) libre desde 2018; Lorca (†1936)
libre desde 2017; **Ortega y Gasset (†1955) NO: hasta 2036**; Cela o Delibes,
protegidos todavía.

Tres trampas que se comen el trabajo:

1. **La traducción tiene derechos propios.** Poe libre, pero la traducción de 1990
   no. Se usa una traducción antigua (siglo XIX) o el original.
2. **El prólogo y las notas** de una edición moderna también están protegidos.
3. **La edición crítica** (fijación del texto, aparato) puede tener derechos aunque
   la obra no los tenga.

## Descargar sin pelearse con la página

- Wikisource: `action=parse&prop=text` y extraer los párrafos (`<p>`) o los versos
  (`ws-poema-line`). Las páginas transcluidas de un escaneo (`<pages index=…>`) no
  dan texto por `prop=wikitext`: hay que pedir el HTML renderizado.
- Gutenberg: bajar el `.txt` en UTF-8; trae cabecera legal que se quita.
- Respetar el límite de peticiones de Wikisource: una petición cada 3–4 segundos,
  o responde 429.

## Elegir el texto según el nivel

| Nivel | Extensión para una sesión | Qué buscar |
|---|---|---|
| A1 | 60–120 palabras | Frases de 5–8 palabras, presente, vocabulario concreto |
| A2 | 150–250 palabras | Pasado simple, diálogo claro, una sola situación |
| B1 | 300–500 palabras | Narración con dos tiempos verbales, algo de subjuntivo |
| B2 | 600–900 palabras | Ironía suave, párrafos largos, léxico abstracto |
| C1 | Texto completo | Ensayo o artículo periodístico sin adaptar |

Criterios que se miran en el texto, no en la ficha del libro:

- longitud media de frase (contar palabras por punto con código);
- densidad de subjuntivo y de tiempos compuestos;
- nombres propios y referencias culturales que haya que explicar;
- si el final se entiende sin conocer la obra entera.

**No se reescribe el texto.** Se recorta por párrafos enteros y se glosa el
vocabulario aparte; reescribir es hacer otra obra y pierde la voz del autor.

## Lo que se entrega para clase

1. El texto, con título y autor, y la fuente exacta al pie.
2. **Glosario de 5 a 8 palabras**, no más: las que impiden entender, no las difíciles.
3. **Tres preguntas**: una de información literal, una de inferencia, una de opinión
   con estructura dada («Yo creo que… porque…»).
4. Si es para leer en alto, marcar las pausas y las palabras que se trababan.

## Errores a evitar

- Dar por libre una obra por estar en una web: comprobar la fecha de muerte.
- Usar una traducción moderna de un clásico libre.
- Coger un texto de 2.000 palabras para una sesión de una hora.
- Reescribir «para simplificar» y llamarlo el texto del autor.
- Presentar un texto con OCR sucio (comas perdidas, `¬`, números de página dentro)
  sin limpiarlo antes.

## Herramienta

`scripts/buscar_texto.py "autor o título"` busca en Wikisource y Gutenberg y, si
puede, dice el año de muerte del autor para calcular si está libre. Requiere solo
la biblioteca estándar.
