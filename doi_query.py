import requests


def buscar_pdf_gratis(doi_url: str, email: str):
    doi = doi_url.replace("https://doi.org/", "").strip()

    # 1. Consultar Unpaywall
    r_unpaywall = requests.get(
        f"https://api.unpaywall.org/v2/{doi}", params={"email": email}, timeout=10
    )
    if r_unpaywall.ok:
        data = r_unpaywall.json()
        best = data.get("best_oa_location") or {}
        if data.get("is_oa") and best.get("url_for_pdf"):
            return {"fuente": "Unpaywall", "pdf_url": best["url_for_pdf"]}

    # 2. Respaldo en Semantic Scholar (muy útil para papers de IEEE/ACM)
    r_s2 = requests.get(
        f"https://api.semanticscholar.org/graph/v1/paper/DOI:{doi}",
        params={"fields": "isOpenAccess,openAccessPdf"},
        timeout=10,
    )
    if r_s2.ok:
        oa_pdf = r_s2.json().get("openAccessPdf") or {}
        if oa_pdf.get("url"):
            return {"fuente": "Semantic Scholar", "pdf_url": oa_pdf["url"]}

    return {"fuente": None, "pdf_url": None}


print(buscar_pdf_gratis("https://doi.org/10.1109/32.177365", "tu_correo@ejemplo.com"))
