# -*- coding: utf-8 -*-
"""
download_pdfs.py — Consulta la disponibilidad Open Access de los 440 papers
de papers_bibtex.csv y descarga los PDFs en pdfs/.

Pipeline:
  Fase 0: clasificar la columna `url` (DOI / PDF directo / sin DOI)
  Fase 1: consulta OA en cascada Unpaywall -> Semantic Scholar -> OpenAlex,
          con caché persistente en oa_cache.json (no se re-consulta al re-ejecutar)
  Fase 2: descarga a pdfs/<id>.pdf con verificación de magic bytes %PDF,
          descargas atómicas (.part -> rename) y reanudables
  Fase 3: reporte descarga_pdfs.csv (440 filas) + verificación final

Uso:
    python download_pdfs.py               # ejecución completa
    python download_pdfs.py --dry-run     # solo Fase 1 (consultas OA), sin descargar
    python download_pdfs.py --verify      # solo verificación del reporte y PDFs
    python download_pdfs.py --limit 10    # prueba con las primeras 10 filas

Ética: solo se descargan URLs reportadas como Open Access por los servicios
consultados; no se evaden bloqueos de publishers (un 403 se registra y se
continúa con las demás ubicaciones OA legítimas).
"""

import argparse
import csv
import json
import re
import shutil
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import quote, urlparse

import requests

ROOT = Path(__file__).resolve().parent
CSV_IN = ROOT / "papers_bibtex.csv"
CSV_OUT = ROOT / "descarga_pdfs.csv"
PDF_DIR = ROOT / "pdfs"
CACHE_PATH = ROOT / "oa_cache.json"

EMAIL = "example@example.com"
UA = f"TextVisPDFScraper/1.0 (+mailto:{EMAIL})"
SESSION = requests.Session()
SESSION.headers["User-Agent"] = UA

DOI_RE = re.compile(r"^https?://(?:(?:dx\.)?doi\.org|doi\.acm\.org)/(10\.\S+)$", re.I)
MIN_PDF_BYTES = 10 * 1024
MAX_PDF_BYTES = 100 * 1024 * 1024
TIMEOUT = (10, 60)  # (conexión, lectura total)
WORKERS = 3

REPORT_HEADER = [
    "id",
    "doi",
    "tipo_url",
    "status",
    "fuente",
    "url_final",
    "archivo",
    "bytes",
    "nota",
]


# ---------------------------------------------------------------- fase 0


def classify(url: str):
    """Devuelve (tipo, doi). tipo: doi | pdf_directo | sin_doi | sin_url."""
    url = (url or "").strip()
    if not url:
        return "sin_url", None
    m = DOI_RE.match(url)
    if m:
        doi = m.group(1).split(".pdf")[0].rstrip("/.,;")
        return "doi", doi
    if ".pdf" in urlparse(url).path.lower():
        return "pdf_directo", None
    return "sin_doi", None


# ---------------------------------------------------------------- fase 1


def load_cache() -> dict:
    if CACHE_PATH.exists():
        try:
            return json.loads(CACHE_PATH.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            print("  [aviso] oa_cache.json corrupto; se reinicia")
    return {}


def save_cache(cache: dict):
    tmp = CACHE_PATH.with_suffix(".json.part")
    tmp.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(CACHE_PATH)


def _api_get(url: str, params: dict = None, backoffs=(0, 2, 4, 8)):
    """GET con reintentos y backoff exponencial ante 429/5xx."""
    for attempt, wait in enumerate(backoffs):
        if wait:
            time.sleep(wait)
        try:
            r = SESSION.get(url, params=params, timeout=15)
        except requests.RequestException:
            if attempt == len(backoffs) - 1:
                return None
            continue
        if r.status_code == 200:
            return r.json()
        if r.status_code in (429, 500, 502, 503, 504):
            continue
        return None  # 404 / 422 / otro: no reintentar
    return None


def unpaywall(doi: str) -> dict:
    data = _api_get(
        f"https://api.unpaywall.org/v2/{quote(doi, safe='/')}", params={"email": EMAIL}
    )
    if data is None:
        return {"found": False, "candidates": []}
    cands = []
    best = data.get("best_oa_location") or {}
    if best.get("url_for_pdf"):
        cands.append(best["url_for_pdf"])
    for loc in data.get("oa_locations") or []:
        u = loc.get("url_for_pdf")
        if u and u not in cands:
            cands.append(u)
    return {"found": True, "is_oa": bool(data.get("is_oa")), "candidates": cands}


def semantic_scholar(doi: str) -> dict:
    data = _api_get(
        f"https://api.semanticscholar.org/graph/v1/paper/DOI:{quote(doi, safe='/')}",
        params={"fields": "isOpenAccess,openAccessPdf"},
    )
    if data is None:
        return {"found": False, "candidates": []}
    pdf = (data.get("openAccessPdf") or {}).get("url")
    return {
        "found": True,
        "is_oa": bool(data.get("isOpenAccess")),
        "candidates": [pdf] if pdf else [],
    }


def openalex(doi: str) -> dict:
    data = _api_get(
        f"https://api.openalex.org/works/doi:{quote(doi, safe='/')}",
        params={"mailto": EMAIL},
    )
    if data is None:
        return {"found": False, "candidates": []}
    cands = []
    best = data.get("best_oa_location") or {}
    if best.get("pdf_url"):
        cands.append(best["pdf_url"])
    for loc in data.get("locations") or []:
        u = (loc or {}).get("pdf_url")
        if u and u not in cands:
            cands.append(u)
    return {
        "found": True,
        "is_oa": bool((data.get("open_access") or {}).get("is_oa")),
        "candidates": cands,
    }


def lookup_doi(doi: str, cache: dict) -> dict:
    """Fase 1 para un DOI: Unpaywall -> S2 -> OpenAlex, con caché."""
    if doi in cache:
        return cache[doi]
    up = unpaywall(doi)
    time.sleep(0.15)  # cortesía
    entry = {
        "unpaywall": {
            "found": up["found"],
            "is_oa": up.get("is_oa"),
            "n": len(up["candidates"]),
        }
    }
    cands = [{"url": u, "fuente": "unpaywall"} for u in up["candidates"]]
    if not cands:
        s2 = semantic_scholar(doi)
        time.sleep(1.0)  # límite ~1 req/s sin API key
        entry["s2"] = {
            "found": s2["found"],
            "is_oa": s2.get("is_oa"),
            "n": len(s2["candidates"]),
        }
        cands += [
            {"url": u, "fuente": "semanticscholar"}
            for u in s2["candidates"]
            if u not in {c["url"] for c in cands}
        ]
    if not cands:
        oax = openalex(doi)
        time.sleep(0.2)
        entry["openalex"] = {
            "found": oax["found"],
            "is_oa": oax.get("is_oa"),
            "n": len(oax["candidates"]),
        }
        cands += [
            {"url": u, "fuente": "openalex"}
            for u in oax["candidates"]
            if u not in {c["url"] for c in cands}
        ]
    entry["candidates"] = cands
    cache[doi] = entry
    save_cache(cache)
    return entry


# ---------------------------------------------------------------- fase 2


def is_valid_pdf(path: Path) -> bool:
    try:
        with open(path, "rb") as f:
            head = f.read(1024)
        return b"%PDF" in head and path.stat().st_size >= MIN_PDF_BYTES
    except OSError:
        return False


def fetch_pdf(url: str, dest: Path):
    """Intenta descargar `url` a `dest`. Devuelve (ok, status, info).

    status: ok | http_<codigo> | no_es_pdf | muy_pequeno | excede_limite | red_error
    """
    tmp = dest.with_name(dest.name + ".part")
    try:
        with SESSION.get(url, timeout=TIMEOUT, stream=True, allow_redirects=True) as r:
            if r.status_code != 200:
                return False, f"http_{r.status_code}", f"HTTP {r.status_code}"
            size = 0
            first = b""
            with open(tmp, "wb") as f:
                for chunk in r.iter_content(65536):
                    if not chunk:
                        continue
                    if len(first) < 1024:
                        first += chunk[: 1024 - len(first)]
                    size += len(chunk)
                    if size > MAX_PDF_BYTES:
                        return False, "excede_limite", ">100MB"
                    f.write(chunk)
            if b"%PDF" not in first:
                return False, "no_es_pdf", "sin magic bytes %PDF (HTML u otro)"
            if size < MIN_PDF_BYTES:
                return False, "muy_pequeno", f"{size} bytes"
        tmp.replace(dest)
        return True, "ok", str(size)
    except requests.RequestException as e:
        return False, "red_error", str(e)[:120]
    finally:
        tmp.unlink(missing_ok=True)


def fetch_pdf_retry(url: str, dest: Path):
    ok, status, info = fetch_pdf(url, dest)
    if not ok and status == "red_error":
        time.sleep(2)
        ok, status, info = fetch_pdf(url, dest)
    return ok, status, info


def process_doi_group(doi: str, canonical_id: str, candidates: list):
    """Descarga el PDF de un grupo de DOI (id canónico = primera fila)."""
    dest = PDF_DIR / f"{canonical_id}.pdf"
    if dest.exists() and is_valid_pdf(dest):
        return ("descargado_cached", None, None, "PDF ya existía (reanudado)")
    if not candidates:
        return (
            "no_oa",
            None,
            None,
            "sin ubicaciones OA en Unpaywall/SemanticScholar/OpenAlex",
        )
    notes = []
    for c in candidates:
        ok, status, info = fetch_pdf_retry(c["url"], dest)
        if ok:
            return ("descargado", c["fuente"], c["url"], f"{info} bytes")
        notes.append(f"{c['fuente']}:{status}")
    return (
        "oa_bloqueado",
        None,
        None,
        f"{len(candidates)} candidatas fallidas ({'; '.join(notes)})",
    )


def process_direct(entry: dict):
    """Descarga un enlace PDF directo del CSV."""
    dest = PDF_DIR / f"{entry['id']}.pdf"
    if dest.exists() and is_valid_pdf(dest):
        return ("descargado_cached", None, None, "PDF ya existía (reanudado)")
    ok, status, info = fetch_pdf_retry(entry["url"], dest)
    if ok:
        return ("descargado", "pdf_directo", entry["url"], f"{info} bytes")
    if status.startswith("http_4") or status in ("no_es_pdf",):
        return ("url_muerto", None, None, f"{status}: {info}")
    return ("url_muerto", None, None, f"{status}: {info}")


# ---------------------------------------------------------------- fase 3


def run(limit: int = 0, dry_run: bool = False) -> int:
    with CSV_IN.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    entries = []
    for r in rows:
        tipo, doi = classify(r["url"])
        entries.append(
            {"id": r["id"], "url": (r["url"] or "").strip(), "tipo": tipo, "doi": doi}
        )
    if limit:
        entries = entries[:limit]
    PDF_DIR.mkdir(exist_ok=True)

    counts = {"doi": 0, "pdf_directo": 0, "sin_doi": 0, "sin_url": 0}
    for e in entries:
        counts[e["tipo"]] += 1
    print(
        f"[Fase 0] filas={len(entries)}  doi={counts['doi']}  "
        f"pdf_directo={counts['pdf_directo']}  sin_doi={counts['sin_doi']}  "
        f"sin_url={counts['sin_url']}"
    )

    # ---- Fase 1: consultas OA (solo DOI únicos, cache-first)
    cache = load_cache()
    todo, seen = [], set()
    for e in entries:
        if e["tipo"] == "doi" and e["doi"] not in cache and e["doi"] not in seen:
            seen.add(e["doi"])
            todo.append(e["doi"])
    print(f"[Fase 1] DOI únicos a consultar: {len(todo)} (ya en caché: {len(cache)})")
    t0 = time.time()
    for n, doi in enumerate(todo, 1):
        lookup_doi(doi, cache)
        if n % 25 == 0 or n == len(todo):
            print(f"  consultas: {n}/{len(todo)} ({time.time() - t0:.0f}s)")
    n_con = sum(1 for d in todo if cache[d]["candidates"])
    print(
        f"[Fase 1] con candidatos OA: {n_con}/{len(todo)} sin OA: {len(todo) - n_con}"
    )

    if dry_run:
        print("[dry-run] Fase 1 completa; no se descargó nada.")
        return 0

    # ---- Fase 2: descargas
    doi_group = {}
    for e in entries:
        if e["tipo"] == "doi":
            g = doi_group.setdefault(e["doi"], {"canonical": e["id"], "others": []})
            if e["id"] != g["canonical"]:
                g["others"].append(e["id"])

    tasks = []  # (clave, función)
    for doi, g in doi_group.items():
        cands = (cache.get(doi) or {}).get("candidates") or []
        tasks.append(
            (
                ("doi", doi),
                lambda d=doi, c=g["canonical"], cc=cands: process_doi_group(d, c, cc),
            )
        )
    for e in entries:
        if e["tipo"] == "pdf_directo":
            tasks.append((("row", e["id"]), lambda ee=e: process_direct(ee)))

    print(f"[Fase 2] tareas de descarga: {len(tasks)} (workers={WORKERS})")
    outcomes = {}
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futs = {pool.submit(fn): key for key, fn in tasks}
        for n, fut in enumerate(as_completed(futs), 1):
            key = futs[fut]
            try:
                outcomes[key] = fut.result()
            except Exception as ex:  # noqa: BLE001
                outcomes[key] = ("error", None, None, str(ex)[:120])
            if n % 25 == 0 or n == len(tasks):
                print(f"  descargas: {n}/{len(tasks)} ({time.time() - t0:.0f}s)")

    # copias para DOI duplicados (mismo paper en varias filas)
    for doi, g in doi_group.items():
        status = outcomes.get(("doi", doi), ("error",))[0]
        if status in ("descargado", "descargado_cached"):
            src = PDF_DIR / f"{g['canonical']}.pdf"
            for oid in g["others"]:
                dst = PDF_DIR / f"{oid}.pdf"
                if not (dst.exists() and is_valid_pdf(dst)):
                    shutil.copyfile(src, dst)

    # ---- ensamble del reporte (orden del CSV de entrada)
    results = []
    for e in entries:
        rid = e["id"]
        if e["tipo"] in ("sin_doi", "sin_url"):
            results.append(
                {
                    "id": rid,
                    "doi": "",
                    "tipo_url": e["tipo"],
                    "status": "sin_doi",
                    "fuente": "",
                    "url_final": "",
                    "archivo": "",
                    "bytes": "",
                    "nota": "URL no contiene DOI"
                    if e["tipo"] == "sin_doi"
                    else "fila sin URL",
                }
            )
            continue
        if e["tipo"] == "pdf_directo":
            status, fuente, urlf, nota = outcomes.get(
                ("row", rid), ("error", None, None, "sin outcome")
            )
        else:
            g = doi_group[e["doi"]]
            c_status, c_fuente, c_urlf, c_nota = outcomes.get(
                ("doi", e["doi"]), ("error", None, None, "sin outcome")
            )
            if rid == g["canonical"]:
                status, fuente, urlf, nota = c_status, c_fuente, c_urlf, c_nota
            elif c_status in ("descargado", "descargado_cached"):
                status, fuente, urlf = "descargado", c_fuente, c_urlf
                nota = f"copia de {g['canonical']} (DOI duplicado)"
            else:
                status, fuente, urlf = c_status, c_fuente, c_urlf
                nota = (c_nota or "") + f" [DOI duplicado; ver {g['canonical']}]"
        path = PDF_DIR / f"{rid}.pdf"
        archivo = path.name if path.exists() else ""
        nbytes = path.stat().st_size if path.exists() else ""
        results.append(
            {
                "id": rid,
                "doi": e["doi"] or "",
                "tipo_url": e["tipo"],
                "status": status,
                "fuente": fuente or "",
                "url_final": urlf or "",
                "archivo": archivo,
                "bytes": nbytes,
                "nota": nota or "",
            }
        )

    with CSV_OUT.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=REPORT_HEADER)
        writer.writeheader()
        writer.writerows(results)
    print(f"[Fase 3] reporte escrito: {CSV_OUT} ({len(results)} filas)")
    return verify()


def verify() -> int:
    """Verificación final: reporte completo y PDFs íntegros."""
    with CSV_IN.open(newline="", encoding="utf-8-sig") as f:
        expected_ids = [r["id"] for r in csv.DictReader(f)]
    problems = []
    with CSV_OUT.open(newline="", encoding="utf-8-sig") as f:
        results = list(csv.DictReader(f))

    got_ids = [r["id"] for r in results]
    if got_ids != expected_ids[: len(got_ids)]:
        problems.append(
            "los ids del reporte no coinciden (en orden) con papers_bibtex.csv"
        )

    summary = {}
    n_files = 0
    for r in results:
        summary[r["status"]] = summary.get(r["status"], 0) + 1
        if r["archivo"]:
            path = PDF_DIR / r["archivo"]
            if not path.exists():
                problems.append(f"{r['id']}: archivo {r['archivo']} no existe")
            elif not is_valid_pdf(path):
                problems.append(f"{r['id']}: {r['archivo']} no es un PDF válido")
            else:
                n_files += 1

    print("== VERIFICACION ==")
    print(f"filas en reporte: {len(results)} (esperado {len(expected_ids)})")
    for k in sorted(summary):
        print(f"  {k}: {summary[k]}")
    print(f"PDFs válidos en disco: {n_files}")
    if problems:
        print("PROBLEMAS:")
        for p in problems[:20]:
            print(f"  - {p}")
        return 1
    print("TODO OK")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--dry-run",
        action="store_true",
        help="solo Fase 1 (consultas OA), sin descargar",
    )
    ap.add_argument(
        "--verify", action="store_true", help="solo verificación del reporte y PDFs"
    )
    ap.add_argument(
        "--limit",
        type=int,
        default=0,
        help="procesar solo las primeras N filas (pruebas)",
    )
    args = ap.parse_args()
    if args.verify:
        return verify()
    return run(limit=args.limit, dry_run=args.dry_run)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
