---
name: comic-aula-catala
description: "Use when creant un còmic per a classe a partir d'un relat."
version: 1.3.0
author: Hermes + Angel Pons
license: MIT
platforms: [linux]
metadata:
  hermes:
    tags: [comic, catala, aula, imatge, vocabulari]
    related_skills: [clase-espanol-cero, grup-conversa-catala, rusc-conversa-catala, pdf-catala-textes]
---

# Còmic per a l'aula

Convertir un relat breu en una vinyeta o una pàgina de còmic per a alumnes
(català A2–B1, nens de reforç escolar, adults que no dominen la llengua).
Objectiu: clar, llegible, barat de fer.

Repo d'origen i exemples: <https://github.com/aph59/comic-aula-catala>

## When to Use

- L'usuari demana un còmic, una vinyeta o una historieta per a classe.
- Cal il·lustrar un fragment de relat amb text dins de la imatge.
- Cal una versió amb bafarades buides perquè els alumnes escriguin diàlegs.
- Cal convertir un còmic aliè (PDF) en text net per a material didàctic.

## Regla que governa tot el procés

**La IA dibuixa; el text el posa un script.** Mai no es demana al model d'imatge
que escrigui res. No coneix l'ortografia (perd accents, trenca la ela geminada,
inventa paraules) i el text queda enganxat als píxels: corregir una coma obliga a
regenerar la imatge i a pagar-ne una altra.

## Enquadrament: el cos sencer, sempre

**Cap personatge no es talla.** A la vinyeta es veu de la cabeza als peus, amb els peus dins del marc i sense tocar les vores. Tallar a mig cos, a la cuixa o pels turmells no es llegeix com una tria de pla: es llegeix com un muntatge descuidat. I a l'aula l'alumne mira el cos sencer per entendre què fa el personatge: el gest dels braços i la postura expliquen més que la cara.

- Al prompt, en anglès: «full body, whole bodies visible from head to feet, feet on the ground, nothing cropped at the edges».
- Composició: les figures a la meitat inferior, el terç superior lliure per a les bafarades. Si les bafarades tapen les cames, la composició està malament; no és excusa per retallar.
- Un personatge pot estar assegut, ajupit o estirat, però sencer dins del marc.
- Conseqüència de mida: a un quart de pàgina (105 × 74 mm) amb dos personatges, els cossos sencers fan uns 35–40 mm i la cara queda petita. Es guanya el gest i es perd l'expressió. Si l'acudit depèn de la cara, es fa la vinyeta més gran (mig pàgina) o es canvia el moment; el que no es fa és retallar el cos.

## Flux

1. **Tria el fragment**: 2–3 frases, una acció visible. Mirar abans les vinyetes ja
   fetes del mateix relat: **una escena ja dibuixada no es repeteix**, ni canviant-ne
   el text. Si l'usuari en demana diverses, que no s'assemblin entre elles: lloc,
   acció i personatges diferents. La regla dels dos personatges és un consell de
   llegibilitat, no un límit: si l'escena és un corro, una festa o una fugida, es
   dibuixen tots els que hi surten.
2. **Guió en text** abans de dibuixar: escena, qui parla, qui pensa, text exacte de
   cada bafarada. S'aprova aquí, que és gratis.
3. **Fitxa de personatges**: 3–4 trets distintius repetits a cada prompt. Amb dibuix
   pla no cal imatge de referència.
4. **Una imatge per vinyeta** (`image_generate`, aspecte `landscape`, 1536 × 1024).
   El prompt, en anglès: estil pla, contorn gruixut, colors vius; **no text, no
   letters, no speech balloons, no captions**; **cossos sencers de cap a peus**;
   espai buit a dalt a l'esquerra i a la dreta per a les bafarades; res important
   a les vores (el muntatge retalla).
4b. **Mirar la imatge abans de muntar-la** (`vision_analyze`): cap lletra ni globus
   dibuixat, cares lliures, **els dos peus dins del marc i cap personatge tocant
   la vora**, espai buit on aniran les bafarades. Una lletra intrusa no
   s'esborra: es torna a generar o es tapa en la composició. Mirar-la costa zero;
   descobrir-ho després d'haver muntat la pàgina, una imatge.
5. **Bafarades amb `scripts/comic_panel.py`** (al repo). Text real amb Comic Neue
   Bold; bafarada i cua pintades com una sola forma amb màscara. El cos de lletra
   **s'ajusta sol**: baixa fins que el bloc deixa 28 px fins al contorn real de la
   forma (no del rectangle), i les línies es tallen al 92 % de l'ample interior per
   no tocar els casquets. Ordre:

   ```
   python3 scripts/comic_panel.py vinyeta.png sortida.png spec.json
   ```

   `spec.json`: `{"size": 44, "bubbles": [{"box": [x0,y0,x1,y1],
   "tail": [[x,y],[x,y],[punta]], "text": "…", "shape": "round"|"cloud"}]}`.
   Sense `text` deixa la bafarada buida (fitxa de l'alumne).

   La font es resol sola: si la ruta del `spec` o `$COMIC_FONT` no existeixen,
   avisa i cau a la Comic Neue de la carpeta de la skill i, si no hi és, a
   DejaVu Sans Bold. No posis rutes absolutes d'una altra màquina al `spec`.

5b. **Verificar la holgura amb números, no a ull**:
   `python3 scripts/check_clearance.py vinyeta.png spec.json` monta tres vegades
   (amb text, sense text i el globus buit sobre un **llenç pla**) i mesura la
   distància mínima de cada lletra al traç. A ull, un text a 8 px del bord «sembla
   bé»; el número no enganya. El mínim ha de superar ~0,8 × `pad`; si no, la caixa
   és petita per a aquest text.
6. **Muntatge de pàgina** a 300 dpi, A4 210 × 297 mm, marges de 15 mm. Un quart de
   pàgina = 105 × 74 mm (1,42:1): la imatge es **retalla pels costats** per encaixar-hi,
   no s'estira. La resta de la pàgina es deixa en blanc amb les caselles marcades
   mentre no hi hagi més vinyetes.

   Es fa amb `scripts/mount_page.py vinyeta.png pagina.png`: posa la vinyeta a dalt a
   l'esquerra, la retalla al centre si cal i marca amb punts la segona fila i la
   segona columna; `--sin-guias` les treu. Escriu el PNG a 300 dpi i el PDF de la
   mateixa pàgina.
7. **Lliurables**: PNG de cada vinyeta, PNG/PDF de la pàgina, el text del còmic en
   document a part (transcripció → vocabulari → expressions figurades) i, sense
   cost, la versió amb bafarades buides i la fitxa de l'alumne.

## Ordre de lectura (el que la IA no sap fer)

- L'ordre es decideix al guió, no a la imatge: dalt→baix, esquerra→dreta.
- Dins d'una vinyeta: primer el diàleg, després el pensament que provoca.
- Pensament en bafarada de núvol; diàleg en bafarada rodona.
- Si no se sap qui parla: «Personatge 1», «Personatge 2».
- Canvi de pàgina: marge clarament més ample que la separació entre vinyetes.
- Els números de pàgina els posa el muntatge, mai el model.

## Cost i disciplina

- Cada vinyeta és una imatge = crèdits. **Preguntar abans de generar.**
- Es lliura el primer resultat; només es regenera si l'usuari ho demana.
- Una prova = una vinyeta, no quatre.

## Altres idiomes

El procés no depèn de l'idioma: només cal una font amb els glifs (Comic Neue
cobreix llatí i grec bàsic; per a ciríl·lic, àrab, CJK o devanagari cal una font
Noto). En àrab o hebreu, a més, l'ordre de les bafarades s'inverteix i cal
`arabic_reshaper` + `python-bidi`.

## Repartiment amb el Taller

La guia viu al repo <https://github.com/aph59/comic-aula-catala> i les quatre skills
juntes a <https://github.com/aph59/skills-taller>. Vía preferent: un **text** amb la
URL i la carpeta de destinació (`/workspace/hermes/skills/`), i demanar verificació
amb el commit i una línia literal del fitxer. El zip només si l'altre agent no té
xarxa cap a GitHub, i llavors l'usuari l'ha d'**adjuntar o reenviar**: «copiar» un
fitxer al Telegram copia el nom, no el fitxer.

**Una sola font de veritat.** S'edita sempre la còpia de la skill i es copia cap al
repo; mai al revés. Copiar del repo a la skill després d'haver arreglat el repo
reverteix l'arreglo sense queixar-se (el fitxer «antic» sobreescriu el bo).

**Els números es discuteixen amb l'eina a la mà.** Si l'altre agent i tu mesureu el
mateix amb mètodes diferents, sortiran xifres diferents i es perdrà la sessió en
reconciliar-les: deixa el script de mesura al repo, que tots dos executin el
mateix, i compara commit + recuento de píxels abans de tornar a mesurar.

## Mesurar el resultat (dues eines)

Totes dues necessiten `pillow`, `numpy` i `scipy` (venv propi si falten). En aquesta
màquina els porta `/opt/data/venvs/pdf/bin/python`; el `python3` del sistema no té
numpy i el script peta amb `ModuleNotFoundError` abans de mesurar res.

**`scripts/check_clearance.py` — la viñeta real.** Munta tres vegades: amb text
i sense sobre la viñeta (per aïllar la tinta de la lletra) i el globus buit sobre
un **llenç pla gris** (d'on surt el traç). Dona el marge mínim de cada globo.
És l'eina per a un muntatge concret:

```
python3 scripts/check_clearance.py vinyeta.png spec.json [comic_panel.py]
```

El mínim ha de superar ~0,8 × `pad` (22 px amb el `pad` de 28). Si no, la caixa
és petita per a aquest text.

**`scripts/check_margins.py` — cinc casos sintètics.** Serveix per comparar
versions del script entre màquines, no per validar una viñeta. Genera els casos,
els mesura i diu la font que fa servir:

```
python3 scripts/check_margins.py [ruta/comic_panel.py]
```

Xifres de referència amb Comic Neue: redondo 485×220 ≈ 49 px · 505×275 ≈ 49 ·
585×315 ≈ 51 · nube 485×220 ≈ 70 · nube 350×170 ≈ 38.

I amb `check_clearance`, mateix cas de nube 485×220: **69,8 px** de mínim i 94,0
de mediana amb Comic Neue. Amb DejaVu (quan la font no es troba) dona 53,6 i 90,0,
i el recompte de píxels de lletra passa de 2.121 a 4.153: aquest número delata
quina font s'ha fet servir encara que ningú ho digui. La font viatja dins de la
skill, a `fonts/`.

Per què dues: sobre una viñeta real la tinta del dibuix es fon amb el contorn del
globo i el mètode de components connexes («la major és el contorn») deixa de
valer. Per això `check_margins` només mesura les seves làmines sintètiques, i la
viñeta real es mesura amb `check_clearance`, que fa **tres** renders: amb text,
sense text i el globo buit sobre un **llenç pla gris** —d'aquest últim surt el
trazo, no de comparar amb la viñeta, que era el que donava 0,0 px.

## Errors ja comesos

- **Repetir una escena ja dibuixada** quan es demanen diverses vinyetes, o escollir
  sempre el moment més còmode en lloc del que demana l'encàrrec.
- **Convertir el consell dels dos personatges en un veto**: un corro de Lirias, una
  festa o una fugida necessiten tots els personatges, encara que quedin petits.
- **Retallar les cames** per fer lloc a les bafarades, o encarregar un pla de mig cos
  sense dir-ho. Va passar a la prova del pi: el Grobic sortia tallat a les cuixes i
  l'hada mitja fora del marc per la dreta. Regla nova: cos sencer, sempre.
- **Deixar un personatge tocant la vora**: el muntatge retalla uns 40 px pels costats
  i se'n menja un tros.
- **Confondre una imatge tova amb un pla massa tancat**: a la prova del pi el traç
  era net a 100 %; el que sobrava era el primer pla. Abans de culpar el model, mirar
  un retall a 100 % i comprovar l'enquadrament.
- Demanar el text dins de la imatge: surt amb faltes i no es pot corregir.
- Dibuixar la cua com un triangle amb contorn: la línia travessa la bafarada.
- **Bafarada de núvol**: amb els bonys sols no tanca i el contorn es cola per dins.
  Cal un **nucli sòlid** i els bonys al voltant (ja resolt a l'script).
- Bafarada petita per escriure-hi a mà: cal fer-la més gran que la de text.
- Ajustar el text «a ojo»: el bloc rectangular contra la forma no serveix de res,
  perquè la curva dels casquets estreba les línies extremes. Es comprova línia per
  línia contra la forma erosionada `pad` px (ja a l'script) i es remata amb
  `check_clearance.py`.
- Si el text surt molt petit, la culpa és de la caixa, no del relleno: engrandir
  la bafarada abans de tocar el `pad` (28 px per defecte).
- **El contorn no es treu de la viñeta**: el relleno blanc del globus i el fons
  real el contaminen (un cel clar dona un número, un bosc fosc un altre, i si la
  làmina ja porta globus, el fantasma del vell compta com a contorn i la distància
  surt 0 px). El traç s'ha de treure de muntar el globus buit sobre un **lienzo
  pla**; la viñeta només serveix per aïllar la tinta de la lletra.
- **La font canvia les xifres sense avisar**: si `comic_panel.py` no troba la
  Comic Neue i cau a DejaVu, els talls de línia canvien i el marge també (69,8 vs
  53,6 px al mateix cas). Els scripts de mesura fixen la font del paquet i
  reenvien el stderr; el recompte de píxels de lletra (2.121 vs 4.153) delata quina
  s'ha fet servir.
- **Citar a la guia un script que no existeix**: en reescriure una skill, comprova
  que cada ruta esmentada (`scripts/x.py`) existeix i s'ha executat almenys una
  vegada; si no, la guia descriu una eina imaginària.
- Inflar el glossari en una vinyeta de dues frases: quatre o cinc entrades, no vint.
- Demanar un pla de detall quan el que ha de quedar clar és el que fan els personatges: a un quart de pàgina, cos sencer i figures una mica més petites llegeixen millor que dos caps grossos.
- **Bafarada enganxada a la vora**: el contorn queda tallat pel marc de la vinyeta i
  sembla un error de retall. Deixa 15–20 px entre el globus i la vora; si no hi cap,
  baixa el globus o estrènya'l, però no el deixis tocant el marc.
- **Bafarada a sobre de l'objecte del gag**: el número de `check_clearance` no ho
  detecta, perquè mesura la lletra contra el contorn del seu propi globus, no la
  composició. Que la pinya a l'aire quedi tapada o tallada pel globus només es veu
  mirant la viñeta sencera després de muntar-la; mira-la sempre, i mou el globus
  abans de tocar la mida de la lletra.
- **Buscar el relat només a la carpeta d'història**: allà només hi ha els correus
  rebuts. Si l'usuari l'ha enviat com a document, el text és a
  `/opt/data/cache/documents`; busca'l allà abans de dir que no el trobes.
