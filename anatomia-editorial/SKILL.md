---
name: anatomia-editorial
description: "Use when estudiando la composición de un texto publicado."
version: 1.0.0
author: Hermes + Angel Pons
license: MIT
platforms: [linux]
metadata:
  hermes:
    tags: [editorial, maquetacion, estructura, creditos, analisis]
    related_skills: [publicacio-didactica-anatomia, pdf-catala-textes, comic-aula-catala, pdf]
---

# Anatomía de textos publicados

Analizar cómo está **compuesto** un texto publicado —portada, índice, jerarquía,
tipografía, referencias, créditos, licencia— para poder (a) transcribirlo bien y
(b) publicar un texto propio con el mismo rigor.

Cubre varias categorías con la misma espina dorsal: **didáctica** (cuadernos de
lengua), **académica** (TFG, TFM, tesis), **narrativa** (relato, leyenda, cuento) y
**ensayo**. Lo que cambia son los campos obligatorios de cada una; lo que se repite
es el método de análisis.

## When to Use

- El usuario manda un PDF/libro y pide «estudiar la composición», no el contenido.
- Hay que imitar el envase de una publicación institucional o académica.
- Hay que revisar si un documento tiene todo lo que debe llevar para publicarse.

## Regla de oro: una categoría, un juego de conclusiones

Las conclusiones de un trabajo académico **no** se mezclan con las de un cuaderno
didáctico ni con las de un relato. Guarda una ficha por obra y un documento por
categoría, y di siempre a qué categoría pertenece cada regla. Mezclarlas produce
plantillas híbridas que no sirven para ninguna de las dos.

## Procedimiento

1. **Conservar el original.** Copia el fichero a una biblioteca estable
   (`biblioteca/<categoría>/`). El usuario los conserva a propósito: sirven para
   revisar las conclusiones meses después.
2. **Medir antes de opinar.** Metadatos con `pypdf` (`Title`, `Author`, `Creator`,
   `outline`), estructura por página (caracteres + imágenes) y tipografía con
   `pdfplumber`, con la receta de medición que describe la skill `pdf` (referencia
   `layout-measurement`). Cuerpos, márgenes y columnas se citan **en puntos,
   medidos**, nunca estimados. Comprueba antes con `python3 -c "import pypdf,
   pdfplumber, pypdfium2"`; si falta alguno, crea un venv propio y usa ese
   intérprete. Con `uv`: `uv venv ~/venvs/pdf && uv pip install pypdf
   pdfplumber pypdfium2`. Sin `uv`: `python3 -m venv ~/venvs/pdf &&
   ~/venvs/pdf/bin/pip install pypdf pdfplumber pypdfium2`. **No escribas rutas
   absolutas de otra máquina.**
3. **Mapear el esqueleto** en una tabla: página → contenido → función. Portada,
   guardas, índice, cuerpo, conclusiones, referencias, créditos, contraportada.
4. **Extraer la jerarquía de epígrafes** tal como aparece (`1.` → `A)` → `a)` →
   `1º` en los trabajos académicos españoles; `TÍTULO / AUTOR / p. N` en los
   cuadernos didácticos).
5. **Comparar dentro de la categoría**: qué se repite (lo obligatorio) y qué
   cambia según el año o la edición (licencia, créditos, tipografía).
6. **Escribir tres piezas**: ficha de la obra, documento de la categoría con las
   reglas, y una plantilla/checklist rellenable.
7. **Entregar**: repositorio en GitHub por categoría (docs + plantilla + skill),
   skill instalada, y para el agente taller **un texto con la URL del repo**, no un
   zip: en Telegram «copiar» un archivo copia su nombre, así que el zip obliga al
   usuario a adjuntarlo o reenviarlo. Pedir al otro agente verificación con pruebas
   (skills instaladas, una línea textual y el commit). Detalle en la skill
   `hermes-agent`, referencia `nous-cloud-workshop.md`. Cierra con **lo
   que le falta al original** (sin marcadores, metadatos con correo, sin licencia):
   eso es lo que un editor debe corregir al publicar.

## Qué mirar siempre

- **Identificación**: tipo de trabajo, institución, curso, autoría, tutoría, área,
  convocatoria. Sin esto no es una publicación, es un documento.
- **Resumen y palabras clave** antes del índice.
- **Índice jerárquico** con página; si el PDF no trae marcadores, el índice no es
  navegable (defecto del entregable).
- **Referencias por bloques** (bibliografía, artículos, jurisprudencia,
  resoluciones, webs), cada uno con su criterio de orden y su formato de cita.
- **Depósito legal: solo en publicaciones editoriales.** En trabajos académicos
  (TFG, TFM, tesis) **no se tramita**; lo que hay es depósito en el repositorio
  institucional y eso lo fija la universidad.
- **Un crédito por oficio**: ilustración, narración, actividades, diseño,
  impresión; y, en publicaciones editoriales, depósito legal, ciudad, año y licencia.
- **Qué falta**: metadatos con nombre real, licencia declarada, marcadores.
- **Quién manda en un trabajo académico**: la **guía vigente del departamento**.
  Extensión, *abstract*, anexos, numeración y portada los fija cada departamento y
  cambian con los años y con la dirección del trabajo; lo estudiado es observación
  de dos obras, no norma. Pedir la guía antes de escribir y seguirla por encima de
  cualquier plantilla.

## Pitfalls

- **Leer el contenido y no el envase**: aquí se estudia cómo está montado, no de
  qué habla. Si el usuario quiere las dos cosas, son dos entregas distintas.
- **Número de archivo ≠ número de serie**: el que manda es el que dice el texto de
  presentación o la portada.
- **Medir con `pypdf`**: su `visitor_text` da `size=1.0`; usa `pdfplumber`.
- **Ver imágenes sueltas de la página**: en documentos compuestos son máscaras;
  renderiza la página y mírala.
- **Dar por buena la primera versión de un estudio** cuando aún faltan obras de la
  misma categoría: una sola obra da el esqueleto, dos dan las variaciones.

## Dónde publicar

`gh` ya está autenticado como **aph59** (scope `repo`): basta
`gh repo create <nombre> --public --source=. --remote=origin --push`. Repos de
esta línea: `comic-aula-catala`, `parlem-tu-i-jo-anatomia`,
`textos-academicos-anatomia` y `skills-taller` (las cuatro skills para el taller).

Nunca subir a un repo público PDFs de terceros ni trabajos depositados por una
universidad: se enlazan, no se copian.

## Dónde está cada categoría

| Categoría | Dónde vive |
|---|---|
| Didáctica catalana («—Parlem tu i jo—») | skill `publicacio-didactica-anatomia` · repo `parlem-tu-i-jo-anatomia` |
| Académica (TFM/TFG UNED) | `references/academico.md` |
| Cómic dentro de una publicación | skill `comic-aula-catala` · repo `comic-aula-catala` |
| Textos y glosarios de PDFs didácticos | skill `pdf-catala-textes` |
