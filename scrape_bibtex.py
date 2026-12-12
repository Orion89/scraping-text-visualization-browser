# -*- coding: utf-8 -*-
"""
Descarga los datos BibTeX de los 440 papers de https://textvis.lnu.se/
(Text Visualization Browser, ISOVIS group) y genera papers_bibtex.csv.

El sitio sirve cada BibTeX como archivo estatico en bibtex/<id>.bib, y la
lista canonica de papers esta en data/content.json (verificado en js/textvisbrowser.js).

Uso:
    python scrape_bibtex.py            # descarga + parseo + CSV
    python scrape_bibtex.py --verify   # solo verificacion del CSV existente

Los .bib descargados se guardan en bibtex/ para auditoria.
"""
import csv
import json
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BASE = "https://textvis.lnu.se"
ROOT = Path(__file__).resolve().parent
BIB_DIR = ROOT / "bibtex"
CONTENT_JSON = ROOT / "content.json"
CSV_OUT = ROOT / "papers_bibtex.csv"
WORKERS = 6
RETRIES = 3

# Campos que ya tienen columna propia (vienen de content.json / cabecera del CSV);
# no se duplican como columnas aplanadas.
SHARED = {"title", "year", "url"}


def http_get(url: str, timeout: int = 30) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "textvis-scraper/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def fetch_content() -> list:
    if CONTENT_JSON.exists():
        data = json.loads(CONTENT_JSON.read_text(encoding="utf-8"))
    else:
        data = json.loads(http_get(f"{BASE}/data/content.json").decode("utf-8"))
        CONTENT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return data


def fetch_bib(entry: dict) -> tuple:
    """Descarga un .bib. Devuelve (id, ok, message)."""
    bib_id = entry["id"]
    dest = BIB_DIR / f"{bib_id}.bib"
    if dest.exists() and dest.stat().st_size > 0:
        return (bib_id, True, "cached")
    url = f"{BASE}/bibtex/{bib_id}.bib"
    last_err = None
    for attempt in range(1, RETRIES + 1):
        try:
            raw = http_get(url)
            dest.write_bytes(raw)
            return (bib_id, True, f"{len(raw)} bytes")
        except Exception as e:  # noqa: BLE001
            last_err = str(e)
            if attempt < RETRIES:
                time.sleep(1.5 * attempt)
    return (bib_id, False, last_err)


def parse_bibtex(text: str) -> dict:
    """Parser minimo de una entrada BibTeX: tipo, clave y campos plano.

    Maneja valores entre llaves (con anidamiento), entre comillas y sin
    delimitadores; los separadores de nivel superior son comas.
    """
    text = text.strip()
    m = re.match(r"@(\w+)\s*\{", text)
    if not m:
        return {"entrytype": "", "bibkey": "", "fields": {}}
    entrytype = m.group(1).lower()

    # Clave: hasta la primera coma al nivel de profundidad 0 (tras la llave de apertura).
    i = m.end()
    depth = 0
    key_chars = []
    while i < len(text):
        c = text[i]
        if c == "{":
            depth += 1
        elif c == "}":
            if depth == 0:
                break  # fin de la entrada
            depth -= 1
        elif c == "," and depth == 0:
            break
        key_chars.append(c)
        i += 1
    bibkey = "".join(key_chars).strip()

    fields = {}
    while i < len(text):
        c = text[i]
        if c == "}":
            if depth == 0:
                break
            depth -= 1
            i += 1
            continue
        if c in ", \t\r\n":
            i += 1
            continue
        # nombre del campo
        j = text.find("=", i)
        if j == -1:
            break
        name = text[i:j].strip().lower()
        i = j + 1
        while i < len(text) and text[i] in " \t\r\n":
            i += 1
        if i >= len(text):
            break
        opener = text[i]
        if opener == "{":
            depth = 1
            i += 1
            start = i
            while i < len(text) and depth > 0:
                if text[i] == "{":
                    depth += 1
                elif text[i] == "}":
                    depth -= 1
                i += 1
            value = text[start:i - 1]
        elif opener == '"':
            i += 1
            start = i
            while i < len(text) and text[i] != '"':
                i += 1
            value = text[start:i]
            i += 1
        else:
            start = i
            while i < len(text) and text[i] not in ",}\r\n":
                i += 1
            value = text[start:i].strip()
        fields[name] = re.sub(r"\s+", " ", value).strip()
        # consumir coma opcional
        while i < len(text) and text[i] in ", \t\r\n":
            i += 1
    return {"entrytype": entrytype, "bibkey": bibkey, "fields": fields}


def build_rows(entries: list) -> tuple:
    """Devuelve (filas, columnas) preparadas para el CSV, en el orden de content.json."""
    # Fase 1: parsear todos los .bib disponibles.
    parsed_by_id = {}
    all_fields = set()
    for entry in entries:
        bib_path = BIB_DIR / f"{entry['id']}.bib"
        if bib_path.exists() and bib_path.stat().st_size > 0:
            # utf-8-sig: 15 .bib del servidor vienen con BOM UTF-8.
            raw = bib_path.read_text(encoding="utf-8-sig", errors="replace")
            parsed = parse_bibtex(raw)
            all_fields.update(parsed["fields"].keys())
            parsed_by_id[entry["id"]] = (parsed, raw)

    field_cols = sorted(all_fields - SHARED)
    header = ["status", "id", "title", "year", "url",
              "entrytype", "bibkey"] + field_cols + ["bibtex_raw"]

    # Fase 2: construir filas en el orden de content.json.
    rows = []
    for entry in entries:
        bib_id = entry["id"]
        if bib_id not in parsed_by_id:
            rows.append({
                "status": "sin_bibtex",
                "id": bib_id,
                "title": entry.get("title", ""),
                "year": entry.get("year", ""),
                "url": entry.get("url", ""),
                "entrytype": "",
                "bibkey": "",
                "bibtex_raw": "",
            })
            continue
        parsed, raw = parsed_by_id[bib_id]
        f = parsed["fields"]
        row = {
            "status": "ok",
            "id": bib_id,
            "title": f.get("title") or entry.get("title", ""),
            "year": f.get("year") or entry.get("year", ""),
            "url": f.get("url") or entry.get("url", ""),
            "entrytype": parsed["entrytype"],
            "bibkey": parsed["bibkey"],
            "bibtex_raw": raw,
        }
        for col in field_cols:
            row[col] = f.get(col, "")
        rows.append(row)

    return rows, header


def download_all(entries: list):
    BIB_DIR.mkdir(exist_ok=True)
    ok = fail = 0
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for n, (bib_id, good, msg) in enumerate(pool.map(fetch_bib, entries), 1):
            if good:
                ok += 1
            else:
                fail += 1
                print(f"  FALLO {bib_id}: {msg}")
            if n % 50 == 0 or n == len(entries):
                print(f"  progreso: {n}/{len(entries)} (ok={ok}, fail={fail})")
    return ok, fail


def verify() -> bool:
    """Verificacion final del CSV generado. Devuelve True si todo pasa."""
    entries = fetch_content()
    expected_ids = [e["id"] for e in entries]
    problems = []

    with CSV_OUT.open(newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        rows = list(reader)

    if len(rows) != 440:
        problems.append(f"esperadas 440 filas de datos, hay {len(rows)}")
    if [r["id"] for r in rows] != expected_ids:
        problems.append("los ids del CSV no coinciden (en orden) con content.json")
    if len({r["id"] for r in rows}) != 440:
        problems.append("hay ids duplicados o faltantes")

    n_ok = sum(1 for r in rows if r["status"] == "ok")
    n_missing = sum(1 for r in rows if r["status"] == "sin_bibtex")
    if n_ok != 438 or n_missing != 2:
        problems.append(f"estado inesperado: ok={n_ok}, sin_bibtex={n_missing} (se esperaban 438/2)")

    # Integridad de bibtex_raw contra el archivo descargado (todos los ok).
    for r in rows:
        if r["status"] != "ok":
            continue
        path = BIB_DIR / f"{r['id']}.bib"
        disk = path.read_text(encoding="utf-8-sig", errors="replace")
        if r["bibtex_raw"] != disk:
            problems.append(f"bibtex_raw no coincide con {path.name}")
            break
        if not r["bibtex_raw"].lstrip().startswith("@"):
            problems.append(f"bibtex_raw de {r['id']} no empieza con '@'")
            break

    # Campos vacios sospechosos en filas ok.
    for r in rows:
        if r["status"] == "ok" and not r["title"]:
            problems.append(f"fila ok {r['id']} sin title")
            break

    print("== VERIFICACION ==")
    print(f"filas de datos: {len(rows)} (esperado 440)")
    print(f"status ok: {n_ok}, sin_bibtex: {n_missing} (esperado 438/2)")
    print(f"columnas: {len(rows[0])}")
    if problems:
        print("PROBLEMAS:")
        for p in problems:
            print(f"  - {p}")
        return False
    print("TODO OK")
    return True


def main() -> int:
    if "--verify" in sys.argv:
        return 0 if verify() else 1

    entries = fetch_content()
    print(f"content.json: {len(entries)} entradas")
    assert len(entries) == 440, "content.json no tiene 440 entradas"

    print("Descargando .bib ...")
    ok, fail = download_all(entries)
    print(f"descarga: ok={ok}, fail={fail}")

    rows, header = build_rows(entries)
    with CSV_OUT.open("w", newline="", encoding="utf-8-sig") as fh:
        writer = csv.DictWriter(fh, fieldnames=header, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({col: row.get(col, "") for col in header})
    print(f"CSV escrito: {CSV_OUT} ({len(rows)} filas + encabezado)")

    # mostrar union de campos encontrados
    field_cols = [c for c in header if c not in
                  ("status", "id", "title", "year", "url", "entrytype", "bibkey", "bibtex_raw")]
    print(f"campos aplanados ({len(field_cols)}): {', '.join(field_cols)}")

    return 0 if verify() else 1


if __name__ == "__main__":
    sys.exit(main())