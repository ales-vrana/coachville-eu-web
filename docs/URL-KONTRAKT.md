# URL kontrakt: coachville.eu

Závazná pravidla pro adresy nového webu. Cíl: po přepnutí domény Google ani návštěvník nepozná rozdíl v adresách. Zdroj pravdy je `data/url-inventar.csv` (398 adres), `data/presmerovani.csv` (228 pravidel) a `data/vyjimky.csv` (48 schválených odchylek).

## 1. Základní nastavení

| Pravidlo | Dnešní chování (ověřeno 7. 12. 2026) | Řešení v novém webu |
|---|---|---|
| Lomítko na konci | `/blog` → 301 → `/blog/` | `trailingSlash: true` v nastavení Next.js |
| Doména | `www.coachville.eu` → 301 → `coachville.eu` | nastavení domén ve Vercelu (hlavní je verze bez www) |
| Protokol | `http://` → 301 → `https://` | Vercel automaticky |
| Velká písmena | `/Coach/Eliska-Cisko/` → 301 → `/coach/eliska-cisko/` | middleware: adresa s velkým písmenem se přesměruje na malá |
| Neexistující adresa | skutečný kód 404 | vlastní stránka 404, kód 404 (ne 200) |
| Jazyk | čeština bez předpony, angličtina pod `/en/` | stejné; `hreflang` jen na homepage a anglické homepage jako dnes. Další anglické adresy jsou v kódu připravené, ale neveřejné (zadání, kap. 2.4) |

## 2. Trasy, které vrací 200

| Vzor | Počet | Zdroj dat | Indexace |
|---|---|---|---|
| `/` | 1 | šablona | index |
| `/nase-kurzy/`, `/nasi-kouci/`, `/chci-se-stat-koucem/`, `/blog/`, `/kontakt/` | 5 | šablony | index |
| `/level-1/`, `/koucovaci-vycvik/`, `/koucovaci-certifikace/`, `/talent-meeting/`, `/startovaci-balicek/` | 5 | `content/pages` | index |
| `/en/homepage-english/` | 1 | šablona | index, dnes bez kanonické adresy (doplnit na sebe) |
| `/coach/[slug]/` | 86 | `content/coaches` | index |
| `/clanek/[slug]/`, `/video/[slug]/`, `/podcast/[slug]/`, `/rozhovor/[slug]/` | 99 | `content/posts`, první část adresy = kategorie | index |
| `/clanek/events/[slug]/` | 1 | článek v podkategorii Eventy | index |
| `/course/[slug]/` | 12 | `content/courses` | index |
| `/blog/page/N/` | N = 2 až 10 | 10 článků na stránku | index |
| `/category/clanek/`, `/category/video/`, `/category/podcast/`, `/category/rozhovor/`, `/category/clanek/events/` | 5 | výpis podle kategorie | index |
| `/category/clanek/page/N/`, `/category/video/page/2/` | 9 | | index |
| `/clanek/`, `/video/`, `/podcast/`, `/rozhovor/`, `/events/`, `/category/events/` | 6 | stejný výpis jako kategorie | 200, kanonická adresa míří na `/category/.../` (jako dnes) |
| `/coach/` + `/coach/page/N/` (N = 2 až 9) | 9 | archiv koučů, 10 na stránku | index |
| `/nasi-kouci/page/N/` (N = 2 až 4) | 3 | 27 koučů na stránku | kanonická adresa míří na `/nasi-kouci/` (jako dnes) |
| `/course/` + `/course/page/2/` | 2 | archiv kurzů | index |
| `/level/level-1/` až `/level/level-4/` | 4 | kurzy podle levelu | index |
| `/tag/[slug]/` | 74 | koučové a články se štítkem | **noindex, follow** (jako dnes) |
| `/feed/` | 1 | RSS posledních článků | |
| `/robots.txt`, `/sitemap_index.xml`, `/post-sitemap.xml`, `/page-sitemap.xml`, `/coach-sitemap.xml`, `/course-sitemap.xml`, `/category-sitemap.xml` | 7 | generované při buildu | |

Poznámky:

- Kategorie článku je součástí adresy. Změna kategorie u existujícího článku by změnila adresu, proto je `url` v hlavičce souboru pevná a build selže, pokud se adresa souboru neshoduje s inventářem.
- `/clanek/page/2/` a `/video/page/2/` dnes vrací 404. Zůstane 404.
- Sitemapa `clickfunnels-sitemap.xml` se ruší (obsahovala jen 2 prázdné stránky). V indexu sitemap ji už neuvádět.
- Ostatní RSS kanály (`/comments/feed/`, `/category/.../feed/`, `/coach/feed/`, `/clanek/slug/feed/`) nejsou odnikud odkazované. Přesměrují se 301 na `/feed/`, respektive na nadřazenou stránku.

### Tři adresy s neviditelným znakem

Slug těchto profilů končí znakem U+FFFC. Adresy je nutné zachovat přesně:

```
/coach/ing-jakub-stefanec%EF%BF%BC/
/coach/monika-razimova%EF%BF%BC/
/coach/hana-masarikova%EF%BF%BC/
```

Navíc přidat čisté adresy bez znaku, které na ně přesměrují 301 (ne naopak, dokud Google zná původní). Test ve fázi 1: obě podoby (zakódovaná i nezakódovaná) vrací 200 na dočasné adrese Vercelu.

## 3. Přesměrování (301)

Úplný seznam je v `data/presmerovani.csv`.

| Skupina | Počet | Příklad |
|---|---|---|
| ID z WordPressu | 210 | `/?p=159` → `/level-1/`, `/?page_id=39` → `/nase-kurzy/` |
| Staré slugy | 8 | `/coach/pavlina-safusova-acc/` → `/coach/pavlina-safusova-pcc/` |
| Jazykové | 3 | `/en/` → `/en/homepage-english/`, `/en/blog/` → `/blog/` |
| Sitemapy | 2 | `/sitemap.xml` → `/sitemap_index.xml` |
| Aliasy | 2 | `/homepage/` → `/`, `/index.php` → `/` |
| Datové archivy | vzor | `/2022/`, `/2022/05/` → `/` |
| Špatná kategorie v adrese | vzor | `/video/je-to-jen-slovo/` → `/clanek/je-to-jen-slovo/` (WordPress to dělá automaticky; v novém webu: pokud slug existuje pod jinou kategorií, přesměrovat) |

Přesměrování podle parametru (`?p=`, `?page_id=`) se v Next.js zapisují pravidlem s podmínkou `has: [{ type: 'query', key: 'p', value: '159' }]`. Generují se ze souboru `content/data/redirects.json`.

## 4. Schválené výjimky (chování se změní)

| Adresy | Dnes | Nově | Proč je to bezpečné |
|---|---|---|---|
| `/author/.../` včetně stránkování (24 zjištěných adres) | 200, noindex | 301 → `/blog/` | nejsou v Googlu (noindex), nejsou v sitemapě |
| `/search/.../`, `/?s=...` | 200, noindex | 301 → `/blog/` | noindex; hledání na webu není v menu ani v šabloně |
| `/clickfunnels/`, `/clickfunnels/automaticky-vytvoreny-koncept/` | 200, index, v sitemapě | 301 → `/` | prázdné technické stránky pluginu |
| `/en/coach/`, `/en/course/` | 200, index, prázdné | 301 → `/coach/`, `/course/` | prázdné archivy |
| `/nakupni-kosik/` | 200, vložený ClickFunnels | 301 → `/` | stránka se už nepoužívá (rozhodnutí Aleše 7. 12. 2026) |
| `/wp-login.php`, `/wp-admin/`, `/wp-json/`, `/xmlrpc.php` | WordPress | 404 | administrace zaniká |

## 5. Co se přebírá 1:1 do hlavičky každé stránky

Z dnešního HTML (uloženo v `05-html-snimek/`, hodnoty v `data/url-inventar.csv`):

- `<title>` a meta description (94 stránek popis nemá; nechat prázdné, doplnit až po spuštění),
- kanonická adresa (pozor na tři vzory, kde nemíří na sebe: `/nasi-kouci/page/N/`, krátké adresy kategorií, štítky kanonickou adresu nemají),
- robots (236 stránek `index` s `max-image-preview:large`, 75 `noindex`, 12 `index`),
- Open Graph (titulek, popis, obrázek, typ `article` nebo `website`),
- strukturovaná data JSON-LD ve stejných typech jako dnes (ověřeno v uloženém HTML): `BreadcrumbList` na všech stránkách; `BlogPosting` + `Person` (autor) + `WebPage` + `WebSite` u 100 článků; u profilů koučů dnes jen `BreadcrumbList`; `Course` + `CourseInstance` + `Offer` u 10 z 12 kurzů; `CollectionPage` + `EducationalOrganization` u 110 výpisů; `Article` u stránek a homepage. Doplnění `Person` u koučů je příležitost na dobu po spuštění.

## 6. Kontrola před přepnutím

```
python3 06-skripty/kontrola-url-parity.py https://novy.coachville.eu data/url-inventar.csv data/vyjimky.csv
```

Skript porovná stavový kód, cíl přesměrování, titulek, popis, kanonickou adresu a robots. Proti dnešnímu webu dává 0 chyb mimo výjimky (ověřeno 7. 12. 2026). Přepíná se až při výsledku „chyb: 0".

Další kontroly ve fázi 3:

1. Všechny adresy médií z `01-podklady/media-urls.txt` (2 679 řádků) vrací 200.
2. Export „Stránky" a „Odkazy" ze Search Console: každá adresa, kterou Google zná nebo na kterou vede zpětný odkaz, vrací 200 nebo 301. Search Console může znát adresy, které crawl nenašel (staré, odjinud odkazované), proto je tento export důležitý.
3. Po přepnutí: v Search Console znovu odeslat `sitemap_index.xml`, 4 týdny sledovat „Nenalezeno (404)" a „Stránka s přesměrováním".

## 7. Přepnutí domény

1. Snížit TTL záznamu pro `coachville.eu` na 300 s alespoň den předem.
2. Změnit jen záznam webu (A nebo CNAME pro `coachville.eu` a `www`). **MX, SPF, DKIM a další záznamy pro e-mail se nemění.**
3. Původní server nechat běžet 30 dní na `stary.coachville.eu` s `noindex` a heslem jako zálohu.
4. Návrat: vrátit záznam webu na původní IP adresu.

## Dodatek 12. 12. 2026: nová adresa `/zkusenosti/`

Po inventuře přibyla na živém webu stránka **Zkušenosti** (`/zkusenosti/`, id 3304, v menu mezi Blog a Kontakt). Je indexovatelná (robots index, follow, canonical na sebe). V sitemapě `page-sitemap.xml` se 12. 12. ve 12:08 ještě neobjevila, ověřit. Nový web ji musí obsloužit na stejné adrese se stavem 200. Inventář má tím 399 adres. Obsah stránky není v exportu ze 7. 12., kopie je v `migrace/obsah-novy/zkusenosti-obsah.html`.

## Dodatek 12. 12. 2026: `/level-1/` je neindexovaná

Na přání majitele má stránka `/level-1/` od 12. 12. 2026 značku `noindex, follow`. Adresa dál existuje a odpovídá 200, jen nemá být ve vyhledávačích ani ve vyhledávání ChatGPT. Nový web: stejná adresa, `noindex, follow`, mimo sitemapu. Kontrola parity má u této adresy očekávat `noindex`.
