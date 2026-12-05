---
name: publicacio-didactica-anatomia
description: "Use when maquetant una publicació didàctica catalana."
version: 1.0.0
author: Hermes + Angel Pons
license: MIT
platforms: [linux]
metadata:
  hermes:
    tags: [publicacio, maquetacio, credits, catala, vxl, editorial]
    related_skills: [pdf-catala-textes, comic-aula-catala, pluma-taller-de-textos]
---

# Anatomia d'una publicació didàctica

Per a quan cal **publicar** un text, no només escriure'l: muntar-lo com un quadern
de la col·lecció «—Parlem tu i jo—» (Voluntariat per la llengua, Generalitat de
Catalunya), o revisar que una publicació porta tot el que ha de portar.

Repo amb l'estudi complet: <https://github.com/aph59/parlem-tu-i-jo-anatomia>

Aquesta és la categoria **didàctica** de la família `anatomia-editorial`, que
cobreix amb el mateix mètode els treballs acadèmics i la narrativa.

## When to Use

- Cal maquetar un text propi amb aparença de publicació institucional.
- Cal revisar si una publicació porta tots els crèdits, la llicència i l'índex.
- Cal extreure les metadades d'un quadern (autors, any, DL, llicència, fonts).
- Cal decidir on va cada element (portada, guarda, relat, còmic, preguntes, lectures, glossari, crèdits, contraportada).

## Les nou hojas, en ordre

1. **Portada**: lema d'una línia (verbs o adjectius del tema), títol gran, sello «—Parlem tu i jo—», avanç del contingut amb autor de cada peça.
2. **Guarda**: paràgraf de presentació («Aquest és el N quadern de la col·lecció...»), agraïment a les parelles lingüístiques i **índex** amb `TÍTOL / AUTOR / p. N` per a les cinc seccions.
3. **Relat** (pp. 3–5): títol, autor, cos a **9,5 pt a dues columnes**, tres il·lustracions (una per idea bàsica) i **firma** al final.
4. **Còmic** (pp. 6–9): quatre pàgines, tipografia pròpia; vegeu la skill `comic-aula-catala`.
5. **«De què parlem?»** (pp. 10–11): titular en majúscules («PARLEM DE ...»), blocs amb subtítol, preguntes obertes i bibliografia amb format `Títol / Autor / Ciutat: Editorial, any`.
6. **«Llegim... en veu alta?»** (pp. 12–13): poema, article, endevinalla, curiositats; cada peça amb títol, cos, autor i **font completa** (`Autor. Obra. Ciutat: Editorial, any`).
7. **«Vocabulari i expressions»** (pp. 14–15): paraula, categoria gramatical, definició, exemple; al final, expressions figurades.
8. **Crèdits**: organisme → departament → direcció general i URL → il·lustracions → narració → activitats didàctiques → disseny → impressió → agraïments → DL → ciutat i any → llicència.
9. **Contraportada**: sello de col·lecció, «VOLUNTARIAT PER LA LLENGUA», web i logos (Generalitat, Cultura, DGPL, CPNL).

## Regles que no es veuen però es noten

- **El número de quadern és el del text de presentació**, no el del nom del fitxer.
- **Cada ofici té el seu crèdit**: il·lustració, narració, activitats i disseny no són el mateix autor.
- **Tota peça aliena porta font**: autor, obra, ciutat, editorial i any. Sense això no es pot publicar.
- **Llicència i DL són obligatoris** en una publicació institucional; des del 2014 la col·lecció fa servir CC BY-NC-ND 4.0.
- **L'índex és la carta de presentació**: títol, autor i pàgina de cada secció.

## Pitfalls

- Barrejar el número d'arxiu amb el número de quadern («1-tens_temps» és el **2n** quadern).
- Posar el còmic amb la tipografia del relat: el còmic té la seva (Founders Grotesk als antics, Wurmics Bravo als nous).
- Oblidar el crèdit de les activitats didàctiques en les edicions noves (Montserrat Torres).
- Copiar una llicència antiga: el 2011 i el 2012 no en portaven; del 2014 ençà sí.
- Posar «Imprès en paper ecològic» en una edició nova: només consta a les antigues.
