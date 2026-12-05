---
name: pdf-catala-textes
description: "Use when a Catalan teaching PDF needs text+glossary."
version: 1.1.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [catala, pdf, didactic, vocabulari, vxl]
    related_skills: [rusc-conversa-catala, grup-conversa-catala]
---

# PDFs didàctics de català → text, vocabulari i expressions

## When to Use

Quan l'usuari envia un PDF de material didàctic de català (VxL, «Anem a casa»,
revistes d'aprenentatge) i vol el text extret, un glossari per a A2–B1, o les dues
coses, sobretot si el PDF porta còmic o maquetació de diverses columnes.

Per a l'Angel: fa voluntariat de català amb parelles (VxL) i li cal convertir els
PDFs del material («Anem a casa» i semblants) en text net + glossari per a
estudiants A2–B1. Ell ja té un prompt propi per a això; aquí hi ha les regles
operatives. El prompt original, condensat, a `references/instruccions-originals.md`.
Estructura i casos ja estudiats de la col·lecció «—Parlem tu i jo—» (fulles
dobles, seccions fixes, tres tipus de còmic): `references/colleccio-parlem-tu-i-jo.md`.

## Còmics: quatre casos, no un

Els quaderns de la col·lecció no porten un sol tipus de còmic. Abans de transcriure, mirar quants caràcters té la pàgina i quantes imatges:

- **Text vectorial en majúscules** (nº 1, *El joc Aualé*): s'extreu sencer; cal separar globo per globo i dir que no hi ha noms d'emisor.
- **Text dibuixat dins la imatge** (nº 2, *Tàijíquán*): la pàgina dona 50–90 caràcters (només l'encapçalament). Cal visió o OCR; no inventar text.
- **Rejilla amb rètols i parla inventada** (nº 3, *La recerca*): separar diàleg de rètol (una adreça postal no és diàleg) i transcriure la parla estrangera tal com és, que és un acudit.
- **Text vectorial en minúscules** (nº 4, *Una gran família!*): s'extreu però l'ordre i l'emisor s'han de reconstruir amb la imatge.

Detall complet a <https://github.com/aph59/comic-aula-catala>.

## Anatomia de la publicació

Cada quadern té nou hojas amb estructura fixa: portada (lema, títol, sello), guarda (presentació + índex amb títol, autor i pàgina), relat, còmic, «De què parlem?», «Llegim... en veu alta?», «Vocabulari i expressions», crèdits i contraportada. Les metadades (autors per ofici, DL, llicència, editorial i any de cada font) estan a <https://github.com/aph59/parlem-tu-i-jo-anatomia>.

## Ordre de treball

1. Extreure el text amb `pypdf` (comprovar si hi ha capa de text; si és un escàner, OCR).
2. **Mirar la geometria abans de llegir res.** Si l'amplada d'una pàgina és
   aproximadament el doble de la seva alçada × 0,83 (per exemple 1225 × 737 enfront
   de 612 × 737 a la portada), aquella pàgina del PDF conté **dues pàgines
   impreses** i s'ha de partir pel centre abans de transcriure. Sense això, el text
   de la pàgina parell i el de la imparell es barregen i el còmic perd l'ordre.
3. Mapejar les pàgines abans de transcriure i dir-li què hi ha a cadascuna; ell
decideix quina part vol.
4. Classificar cada pàgina de còmic (vegeu «Còmics: tres variants») abans de triar
el mètode. No tots els còmics es llegeixen igual.
5. Si el còmic és rasteritzat, llegir les pàgines com a imatge amb visió,
identificar primer l'estructura de la pàgina (franges → vinyetes) i només després
assignar globus.
6. Entregar sempre en aquest ordre: **transcripció** → **vocabulari i expressions**
→ **expressions figurades destacades**. Res més.

## Còmics: tres variants

Els còmics d'una mateixa col·lecció poden estar fets de tres maneres, i cada una
necessita un mètode diferent. Es distingeixen pel text que en surt:

| Senyal | Variant | Mètode |
|---|---|---|
| Text en majúscules, frases completes, un globus per bloc | Text vectorial ordenat | Extreure i agrupar per vinyeta |
| Text en minúscules, frases truncades, sense puntuació final | Text vectorial desordenat | Extreure, però reordenar i atribuir amb la imatge |
| Menys de ~200 caràcters i més de 3 imatges a la pàgina | Text rasteritzat | Visió o OCR: el text és dibuix |

La visió només cal a les pàgines de còmic rasteritzat, no al document sencer.
Abans de transcriure, comprovar sempre si el text surt dins d'una imatge o com a
text real: és el que decideix si cal mirar o només extreure.

## Transcripció

- Només text: fora imatges, icones, números de pàgina, encapçalaments repetits.
- Conservar títols, autors i ortografia original. No resumir, no comentar, no
interpretar, no inventar activitats.
- Reconstruir l'ordre real de lectura quan la maquetació el trenca (columnes,
revistes, còmics). Unir fragments del mateix paràgraf; separar paràgrafs.
- **Guions de tall:** una línia que acaba en guió i la següent que comença en
minúscula és una paraula partida («espec-» / «tador»). Unir-les sempre; si no, el
glossari s'omple de paraules trencades. No unir quan el guió separa una paraula
composta o una enumeració.
- **Encapçalaments i numeració:** fora els títols corrents repetits i els números
de pàgina («El joc Aualé, 6 7», «De què parlem? 10 11»).
- **Una fulla pot tenir dos textos:** el còmic pot compartir pàgina amb un
altre article. Separar per blocs, no per pàgina.
- Còmics: cada pàgina és una unitat; dalt→baix, esquerra→dreta; si dues vinyetes
estan apilades, primer la de dalt. Dins d'una vinyeta: dalt-esquerra,
dalt-dreta, baix-esquerra, baix-dreta. Primer diàleg, després pensament.
- Si no es pot reconstruir amb seguretat: `[fragment il·legible o incomplet]`,
mai contingut inventat.

## Vocabulari i expressions

- Integrar el glossari original del PDF **sense tocar-ne les definicions** i
ampliar-lo. Ordre alfabètic amb capçaleres de lletra.
- Format obligatori, sense línies en blanc:

```
Paraula: definició.
Exemple: frase contextualitzada.
```

- Llenguatge senzill; res de definicions circulars ni més difícils que la paraula.
- Criteri exhaustiu: davant del dubte, incloure l'entrada (verbs poc freqüents,
adjectius, locucions, col·locacions, vocabulari cultural).
- Segona passada completa del text només per caçar paraules que un A2–B1 podria
desconèixer.

## Expressions figurades

Mateix format (expressió + exemple). Incloure frases fetes, locucions, metàfores,
comparacions i personificacions del text, i les habituals del tema encara que no
hi apareguin literalment. Segona lectura dedicada només al llenguatge figurat.

## Respostes llargues

Tallar en el punt natural, preguntar «¿Vols continuar amb el següent fragment?»
i reprendre exactament on es va quedar quan digui «continua», sense repetir res.
En acabar-ho tot, escriure només `FI DEL CONTINGUT`.

## Detalls que importen

- El resultat ha de poder enganxar-se a Word tal qual.
- No descriure imatges ni explicar el procés.
- Els destinataris són aprenents reals, no acadèmics: vocabulari útil per parlar,
no erudició.
