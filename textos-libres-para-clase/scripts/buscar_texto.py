#!/usr/bin/env python3
"""Busca textos libres para clase: Wikisource, Gutenberg y año de muerte del autor.

    python3 buscar_texto.py "quiroga"
    python3 buscar_texto.py "el almohadón de plumas"

Solo biblioteca estándar. Wikisource limita las peticiones: se hace una por
búsqueda y con pausa.
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import date

UA = {"User-Agent": "clase-espanol/1.0 (busqueda de textos de dominio publico)"}
HOY = date.today().year


def get_json(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def wikisource(q):
    url = ("https://es.wikisource.org/w/api.php?action=query&list=search&format=json"
           f"&srlimit=8&srsearch={urllib.parse.quote(q)}")
    try:
        d = get_json(url)
        return [r["title"] for r in d["query"]["search"]]
    except Exception as e:
        return [f"(error: {type(e).__name__})"]


def gutenberg(q):
    """Primero la API de gutendex; si falla, la búsqueda HTML de gutenberg.org."""
    try:
        d = get_json(f"https://gutendex.com/books?search={urllib.parse.quote(q)}", timeout=15)
        out = []
        for b in d.get("results", [])[:8]:
            autores = ", ".join(
                f"{a['name']} (†{a.get('death_year')})" if a.get("death_year") else a["name"]
                for a in b.get("authors", [])[:2])
            muertes = [a.get("death_year") for a in b.get("authors", []) if a.get("death_year")]
            out.append((b["title"], autores, b.get("download_count") or 0, muertes))
        if out:
            return out, "gutendex"
    except Exception:
        pass
    # alternativa: página de búsqueda clásica
    try:
        req = urllib.request.Request(
            f"https://www.gutenberg.org/ebooks/search/?query={urllib.parse.quote(q)}", headers=UA)
        with urllib.request.urlopen(req, timeout=25) as r:
            h = r.read().decode("utf-8", "replace")
        titulos = re.findall(r'<span class="title">(.*?)</span>.*?<span class="subtitle">(.*?)</span>',
                             h, re.S)
        out = []
        for titulo, autor in titulos[:8]:
            if titulo.lower().startswith(("authors", "titles", "subjects")) or "matches your search" in autor:
                continue
            limpia = lambda s: re.sub(r"<[^>]+>", "", s).strip()
            m = re.search(r"(\d{4})", limpia(autor))
            out.append((limpia(titulo), limpia(autor), 0, [int(m.group(1))] if m else []))
        return (out, "gutenberg.org") if out else ([], "sin resultados")
    except Exception as e:
        return [], f"error {type(e).__name__}"


def wikidata_muerte(nombre):
    """Año de fallecimiento del autor según Wikidata, si se le encuentra."""
    try:
        s = get_json("https://www.wikidata.org/w/api.php?action=wbsearchentities&format=json"
                     f"&language=es&limit=1&search={urllib.parse.quote(nombre)}", timeout=20)
        if not s.get("search"):
            return None
        qid = s["search"][0]["id"]
        d = get_json(f"https://www.wikidata.org/wiki/Special:EntityData/{qid}.json", timeout=20)
        ent = d["entities"][qid]
        for claim in ent.get("claims", {}).get("P570", []):
            valor = claim["mainsnak"].get("datavalue", {}).get("value", {}).get("time", "")
            m = re.match(r"[+-](\d{4})", valor)
            if m:
                return int(m.group(1))
    except Exception:
        return None
    return None


def estado(muerte):
    if not muerte:
        return "sin dato de fallecimiento: comprobar a mano"
    limite = muerte + (81 if muerte < 1987 else 71)   # 1 de enero del año siguiente
    if limite <= HOY:
        return f"LIBRE en España desde {limite}"
    return f"protegido hasta {limite}"


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    q = " ".join(sys.argv[1:])
    print(f"Búsqueda: «{q}»\n")

    print("WIKISOURCE (español)")
    for t in wikisource(q):
        print(f"  · {t}")
    time.sleep(1.5)

    print("\nGUTENBERG")
    libros, fuente = gutenberg(q)
    muertes = []
    for titulo, autores, descargas, m in libros:
        extra = f" · {descargas} descargas" if descargas else ""
        print(f"  · {titulo[:70]} — {autores}{extra}")
        muertes += [x for x in m if x]
    if not libros:
        print(f"  ({fuente})")

    print("\nDOMINIO PÚBLICO (regla española)")
    if not muertes:
        año = wikidata_muerte(q)
        if año:
            print(f"  Wikidata da fallecimiento en {año}: {estado(año)}")
        else:
            print("  sin año de fallecimiento: comprobarlo a mano antes de publicar")
    else:
        for m in sorted(set(muertes)):
            print(f"  fallecido en {m}: {estado(m)}")

    print("\nRecuerda: la traducción y el prólogo de una edición moderna tienen")
    print("sus propios derechos aunque la obra esté libre.")


if __name__ == "__main__":
    main()
