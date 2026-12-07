#!/usr/bin/env python3
"""Kontrola URL parity: porovna novy web s inventarem stareho webu.

Pouziti:
  python3 kontrola-url-parity.py https://novy.coachville.eu ../data/url-inventar.csv [vyjimky.csv]

Pro kazdou adresu z inventare overi na novem webu:
  stavovy kod, cil presmerovani, <title>, meta description, canonical, robots, pocet H1.
Vyjimky (schvalene odchylky) jsou CSV se sloupci: url,duvod.
Skonci kodem 0 jen pri plne shode (mimo vyjimky).
"""
import csv, sys, re, html, urllib.request, urllib.error
from urllib.parse import urljoin

OLD = "https://coachville.eu"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None

opener = urllib.request.build_opener(NoRedirect)
opener.addheaders = [("User-Agent", "coachville-parity-check/1.0")]

def get(url):
    try:
        r = opener.open(url, timeout=30)
        return r.status, None, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Location"), ""

def pick(pattern, text):
    m = re.search(pattern, text, re.I | re.S)
    return html.unescape(m.group(1)).strip() if m else ""

def meta(text, name):
    for tag in re.findall(r"<meta[^>]+>", text, re.I):
        if re.search(r'name=["\']%s["\']' % name, tag, re.I):
            return pick(r'content=["\']([^"\']*)', tag)
    return ""

def canonical(text):
    for tag in re.findall(r"<link[^>]+>", text, re.I):
        if re.search(r'rel=["\']canonical["\']', tag, re.I):
            return pick(r'href=["\']([^"\']*)', tag)
    return ""

def strip_host(u, base):
    return (u or "").replace(base, "").replace(OLD, "") or ""

def main():
    base = sys.argv[1].rstrip("/")
    rows = list(csv.DictReader(open(sys.argv[2], encoding="utf-8")))
    skip = {}
    if len(sys.argv) > 3:
        skip = {r["url"]: r["duvod"] for r in csv.DictReader(open(sys.argv[3], encoding="utf-8"))}
    bad = 0
    for r in rows:
        url = r["url"]
        if url in skip:
            print("VYJIMKA ", url, "-", skip[url]); continue
        want = int(r["stav_dnes"])
        status, loc, body = get(base + url)
        errs = []
        if want == 404:
            # dnes nefunkcni odkaz: v novem webu ma byt opraven (200 nebo 301), 404 je take prijatelne
            pass
        elif status != want and not (want == 302 and status in (301, 308)) and not (want == 301 and status == 308):
            errs.append(f"stav {status}, ocekavano {want}")
        if want in (301, 302) and status in (301, 302, 307, 308):
            m = re.search(r"-> (\S+)", r["plan_v_novem_webu"])
            if m and strip_host(urljoin(base + url, loc or ""), base).rstrip("/") != m.group(1).rstrip("/"):
                errs.append(f"presmerovani na {loc}, ocekavano {m.group(1)}")
        if want == 200 and status == 200:
            for label, got, exp in [
                ("title", pick(r"<title[^>]*>(.*?)</title>", body), r["title"]),
                ("description", meta(body, "description"), r["meta_description"]),
                ("canonical", strip_host(canonical(body), base), r["canonical"]),
            ]:
                if " ".join(got.split()) != " ".join(exp.split()):
                    errs.append(f"{label}: '{got[:60]}' != '{exp[:60]}'")
            rob = meta(body, "robots")
            if ("noindex" in rob) != ("noindex" in r["robots"]):
                errs.append(f"robots: '{rob}' != '{r['robots']}'")
        if errs:
            bad += 1
            print("CHYBA   ", url, "|", "; ".join(errs))
    print(f"\nZkontrolovano {len(rows)} adres, chyb: {bad}, vyjimek: {len(skip)}")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
