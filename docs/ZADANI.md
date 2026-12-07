# Zadání: přestavba coachville.eu z WordPressu na GitHub + Vercel

Verze 1.1, 7. 12. 2026 (doplněna rozhodnutí Aleše k otevřeným otázkám, kap. 9). Připraveno z úplného průchodu webu (336 adres z crawlu + 62 dalších adres, které WordPress generuje sám), z exportu WordPressu (coachville.WordPress.2026-12-07.xml) a z rozboru šablony.

Rozhodnutí Aleše, ze kterých zadání vychází:

1. Obsah se po přestavbě spravuje přes Claude a GitHub (soubory v repozitáři, žádný admin).
2. Nový web vypadá stejně jako dnešní, známé chyby se rovnou opraví.
3. Profily koučů spravuje jen tým CoachVille, koučové se nepřihlašují.
4. Zdroj obsahu je export z WordPressu doplněný o živý web.

Klíčová podmínka celého projektu: **žádná adresa, kterou dnes Google zná, se nesmí změnit ani přestat fungovat.** Tomu je věnována kapitola 3 a samostatný soubor `02-URL-KONTRAKT.md`.

---

## 1. Co dnes na webu je (inventář)

| Typ obsahu | Počet | Vzor adresy | Poznámka |
|---|---|---|---|
| Stránky | 12 zveřejněných | `/nazev/` | 7 z nich má obsah natvrdo v šabloně (v exportu jsou prázdné) |
| Profily koučů | 86 zveřejněných | `/coach/slug/` | + 5 konceptů a 1 v koši, ty se nepřenáší |
| Články a videa | 100 zveřejněných | `/clanek/slug/` (83), `/video/slug/` (14), `/podcast/slug/` (2), `/rozhovor/slug/` (1) | 1 článek má adresu `/clanek/events/slug/`; + 10 konceptů a 6 soukromých |
| Kurzy | 12 zveřejněných | `/course/slug/` | + 4 soukromé a 2 koncepty |
| Archivy štítků | 74 živých | `/tag/slug/` | všechny mají noindex |
| Archivy kategorií | 5 | `/category/clanek/` atd. | indexované, jsou v sitemapě |
| Stránkování | 66 adres | `/blog/page/N/`, `/coach/page/N/`, `/nasi-kouci/page/N/`, `/category/.../page/N/` | |
| Archivy levelů | 4 | `/level/level-1/` až `level-4` | indexované |
| Anglická verze | 1 stránka | `/en/homepage-english/` | `/en/` na ni přesměrovává |
| Média | 701 originálů, 2 650 souborů včetně zmenšenin, 275 MB | `/wp-content/uploads/RRRR/MM/soubor` | staženo do složky `02-media-puvodni` |

Stránky s obsahem natvrdo v šabloně (texty je nutné převzít z živého HTML, ne z exportu): Homepage, Naše kurzy, Naši kouči, Chci se stát koučem, Blog, Kontakt, Homepage English.

Stránky s obsahem v editoru: Level 1, Koučovací výcvik, Koučovací certifikace, Talent Meeting, Startovací balíček.

### Technika dnešního webu

- WordPress s vlastní šablonou „Mrstikm Naked" (autor Martin Mrštík). Šablona je malá: jeden soubor stylů (58 kB, 2 984 řádků), jeden skript (3,4 kB), 46 obrázků a ikon, 18 řezů písma Gotham.
- Obsah koučů, článků a kurzů je v blokovém editoru (Gutenberg). Používá se jen úzká sada bloků: odstavec, nadpis, skupina, sloupce, obrázek, seznam, tlačítko, embed, cover.
- Pluginy, které mají vliv na veřejný web: Rank Math (SEO, sitemapy, strukturovaná data), Polylang (čeština + 1 anglická stránka), Contact Form 7 + reCAPTCHA v3 (4 formuláře), ACF (3 vlastní pole), ClickFunnels (1 stránka), Menu Image, GTM4WP.
- Měření: Google Tag Manager `GTM-5X4KB967`, Meta Pixel `884397061610419` vložený přímo do stránky, reCAPTCHA v3 na všech 323 stránkách.
- Posuvníky: knihovna Swiper 8 načítaná z cizí CDN (unpkg.com).

---

## 2. Cílová architektura

| Oblast | Rozhodnutí | Proč |
|---|---|---|
| Framework | Next.js (App Router), vše generované staticky při buildu | stejný stack jako poznej.coachville.eu a přípravný kurz, žádná nová technologie |
| Hosting | Vercel, nasazení z GitHubu | stávající praxe |
| Repozitář | nový, samostatný: `ales-vrana/coachville-eu-web` (stejný účet jako `poznej-coachville`) | oddělené od ostatních projektů |
| Obsah | soubory v `content/` (viz 2.1) | rozhodnutí 1 |
| Styly | původní `custom.css` převzatý beze změny jako globální styl + potřebná část stylů bloků WordPressu | nejrychlejší a nejjistější cesta k totožnému vzhledu; přepis do jiného systému až po spuštění |
| Obrázky | původní soubory na původních adresách v `public/wp-content/uploads/` + optimalizace přes komponentu obrázků | adresy obrázků jsou také indexované (Google Obrázky) |
| Písmo | **Montserrat** (volná licence OFL), soubory uložené přímo ve webu, žádné načítání z cizích serverů | rozhodnutí O5: licence na Gotham není doložená. Je to jediná vědomá změna vzhledu; váhy se namapují 1:1 (100 až 900), rozdíly v šířce znaků se doladí na referenčních snímcích |
| Formuláře | serverová funkce na Vercelu: oznámení e-mailem na web@coachville.eu přes Resend; newsletter navíc přidá adresu do Ecomailu | rozhodnutí O1 |
| Jazyky | čeština jako hlavní, angličtina připravená, ale neveřejná (viz 2.4) | rozhodnutí O8 |
| Měření | stejný kontejner GTM, stejné ID Pixelu, nově lišta souhlasu s cookies | viz kap. 6 |

### 2.1 Struktura obsahu v repozitáři

```
content/
  coaches/eliska-cisko.md        86 souborů
  posts/je-to-jen-slovo.md       100 souborů
  courses/transformacni-koucovani.md   12 souborů
  pages/level-1.md               5 stránek z editoru
  data/menu.json, footer.json, tags.json, redirects.json
public/
  wp-content/uploads/...         média na původních adresách
  wp-content/themes/mrstikm-naked/assets/...   písma a ikony na původních adresách
```

Každý soubor má hlavičku (frontmatter) a tělo. Tělo je v první verzi HTML převzaté z WordPressu (v Markdownu je HTML platné), aby vzhled seděl 1:1. Nové texty se už píší v běžném Markdownu.

Hlavička profilu kouče:

```yaml
titulek: "Eliška Cisko, PCC"
slug: eliska-cisko            # určuje adresu, NIKDY neměnit
url: /coach/eliska-cisko/
datum: 2022-05-11
foto: /wp-content/uploads/...
certifikace: /wp-content/uploads/...   # odznak ACC / PCC / MCC
stitky: [kariera, osobni-rozvoj, podnikani]
rezervace_url: https://calendly.com/...
rezervace_text: "Rezervovat termín úvodní konzultace"
seo: { title, description, og_image }
```

Tělo profilu má čtyři pevné části, které dnes mají všechny profily (86 z 86): úvod pod hlavičkou (`coach-afterhero`), tlačítko rezervace (`rezervace`), „O mně" (`o-mne`), reference v posuvníku (`coach-reference`, má 83 z 86).

Hlavička článku navíc: `kategorie`, `autor`, `nahled`, `perex`. Hlavička kurzu navíc: `level`, `delka_tydny`, `praxe_hodin`, data pro strukturovaná data kurzu.

Připravená data: všech 210 položek je už převedeno do JSON v `03-obsah-export/` (hlavička + čisté HTML + původní bloky WordPressu).

### 2.2 Šablony stránek (11 kusů)

| Šablona | Kde se použije | Referenční snímek |
|---|---|---|
| Homepage | `/`, `/en/homepage-english/` | 01, 18 |
| Naše kurzy | `/nase-kurzy/` (kurzy seskupené podle levelu) | 02 |
| Naši kouči | `/nasi-kouci/` + stránkování | 03 |
| Chci se stát koučem | `/chci-se-stat-koucem/` | 04 |
| Výpis článků | `/blog/`, kategorie, štítky, levely, archivy typů | 05, 16, 17, 20, 21 |
| Kontakt | `/kontakt/` | 06 |
| Obecná stránka z editoru | Level 1, Koučovací výcvik, Certifikace, Talent Meeting, Startovací balíček | 07 až 11 |
| Detail článku | `/clanek/`, `/video/`, `/podcast/`, `/rozhovor/` | 12, 13, 22 |
| Profil kouče | `/coach/slug/` | 14 |
| Detail kurzu | `/course/slug/` | 15 |
| Stránka 404 | vše neexistující | 19 |

Společné části: hlavička s menu (5 položek) a mobilním menu, patička (provozovatel, menu, sociální sítě, 4 certifikační loga, copyright), vyskakovací kontaktní formulář (otevírá se kliknutím na jakýkoli odkaz s `href="#"`), posuvník článků, blok „newsletter + krátká konzultace".

Referenční snímky všech šablon pro počítač (1440 px) i mobil (390 px) jsou ve složce `04-screenshoty/`. Vznikly 7. 12. 2026 v prohlížeči Chromium s původním písmem Gotham a slouží jako vzor pro porovnání nového webu se starým. Vložený obsah třetích stran (Vimeo, Calendly, reCAPTCHA) na nich není.

### 2.3 Chování, které je nutné zachovat

1. **Naši kouči se řadí náhodně.** Při každém načtení `/nasi-kouci/` je jiné pořadí (ověřeno dvěma načteními), 27 koučů na stránku, 4 stránky. Je to férové střídání koučů. Na statickém webu se to řeší zamícháním v prohlížeči po načtení, případně pravidelným přegenerováním stránky (např. každou hodinu).
2. Homepage ukazuje pevných 6 koučů v posuvníku (pořadí se nemění).
3. Profil kouče ukazuje dole 3 další kouče (náhodně).
4. Blog: 10 článků na stránku, řazeno od nejnovějšího, filtr podle kategorie vede na adresy `/category/.../`.
5. Posuvníky (Swiper): články (1 sloupec, od 900 px 2), kouči na homepage (1,8 / 3 / 4 / 5 / 6 podle šířky), reference kouče (1).
6. Karty kurzů ve skupině mají srovnanou výšku nadpisu a popisu (dnes skriptem, nově čistě přes CSS).
7. Videa: 18 stránek s Vimeo, 2 s YouTube. Calendly vložené na stránce Talent Meeting.

### 2.4 Připravenost na angličtinu (rozhodnutí O8)

Čeština je hlavní jazyk a zůstává na adresách bez předpony. Angličtina se připraví tak, aby šla zapnout bez přestavby:

1. Všechny texty rozhraní (menu, tlačítka, patička, formuláře, hlášky) jsou ve slovníku `messages/cs.json`, ne natvrdo v šablonách. Anglický slovník `messages/en.json` vznikne překladem.
2. Obsah má jazyk ve struktuře složek: `content/cs/...` a `content/en/...`. Anglický soubor se páruje s českým přes pole `preklad_id`, takže přepínač jazyka ví, kam vést.
3. Trasy pro `/en/...` v kódu existují od začátku, ale řídí je jeden přepínač v nastavení (`EN_VEREJNE=false`). Dokud je vypnutý, anglické stránky se negenerují, nejsou v sitemapě a přepínač jazyka se nezobrazuje.
4. Po zapnutí: `hreflang` mezi páry stránek, anglická sitemapa, přepínač jazyka v hlavičce.
5. Dnešní `/en/homepage-english/` zůstává veřejná přesně jako dnes (je v Googlu). Až vznikne plná anglická verze, stane se z ní `/en/` a stará adresa se přesměruje.
6. Anglické adresy (slugy) se určí až při překladu. Doporučení: anglické slugy pro stránky a kurzy, u koučů stejný slug jako v češtině.

Co to stojí teď: zhruba den práce navíc ve fázi 1 (slovník místo textů natvrdo). Co to ušetří potom: překlad bude práce s texty, ne s kódem.

---

## 3. URL kontrakt (klíčová podmínka)

Úplná pravidla a tabulky jsou v `02-URL-KONTRAKT.md`, seznam všech 398 adres s plánem pro každou je v `data/url-inventar.csv`. Shrnutí:

1. **Každá adresa, která dnes vrací 200, bude vracet 200 na stejné adrese.** Včetně lomítka na konci (v Next.js nastavení `trailingSlash: true`).
2. **Každé dnešní přesměrování zůstane** (adresa bez lomítka na adresu s lomítkem, velká písmena na malá, `www` na verzi bez `www`, `http` na `https`, staré slugy na nové, `?p=ID` na hezkou adresu, `/en/` na `/en/homepage-english/`, `/sitemap.xml` na `/sitemap_index.xml`).
3. **Titulek, meta popis, kanonická adresa, robots a strukturovaná data se převezmou 1:1** z dnešního HTML. Vylepšovat se budou až po spuštění, postupně a měřeně.
4. **Sitemapy zůstanou na stejných adresách** (`/sitemap_index.xml` a 5 dílčích), protože je tak má Google nahrané.
5. **Média zůstanou na stejných adresách** `/wp-content/uploads/...`.
6. **Brána před spuštěním:** skript `kontrola-url-parity.py` projde všech 398 adres na novém webu a porovná stav, cíl přesměrování, titulek, popis, kanonickou adresu, robots a H1 s dneškem. Spouští se až při 100% shodě (výjimky jsou jen ty výslovně schválené v tabulce výjimek).

Tři adresy mají ve slugu neviditelný znak (U+FFFC), který se v adrese zapisuje jako `%EF%BF%BC`: profily Jakub Štefanec, Monika Rázimová, Hana Masaříková. Google je zná v této podobě, proto se zachovají přesně a navíc se přidá čistá adresa, která na ně přesměruje. Je to nejrizikovější místo směrování a testuje se jako první.

---

## 4. Chyby, které se opraví při přestavbě

| # | Chyba | Rozsah | Oprava |
|---|---|---|---|
| 1 | Nefunkční Calendly `cveurope1` | 56 stránek (výzva na konci článků) | nahradit za `cveurope` |
| 2 | Obrázky načítané ze staré IP adresy serveru `164.92.209.190` přes http | 39 obrázků na 25 stránkách: hlavní obrázek všech 12 kurzů a stránky Level 1, fotky u referencí na 12 profilech koučů | přepsat na `/wp-content/uploads/...` |
| 3 | Odkazy na štítky, které vedou na 404 | 10 štítků na profilech koučů | sjednotit slugy štítků (Polylang vytvořil dvojice `sport` a `sport-cs`) |
| 4 | Odkaz „Detail kurzu" na `/level-3` (404) | stránka Naše kurzy | opravit cíl |
| 5 | Patička: ikony sítí vedou na `facebook.com`, `instagram.com` atd. | všech 323 stránek | doplnit skutečné profily CoachVille |
| 6 | Odkaz bez domény `http://leaderi-a-skvela-komunikace...` | 1 článek | opravit na `/clanek/.../` |
| 7 | E-maily z formulářů chodí neúplné: šablona e-mailu používá pole `[your-name]`, `[your-subject]`, `[your-message]`, která ve formulářích nejsou (formuláře mají `name-surname` a `your-tel`) | 3 ze 4 formulářů | nový formulář pošle jméno, telefon, e-mail a adresu stránky, ze které byl odeslán |
| 8 | 87 % obrázků nemá alternativní text (2 022 z 2 312 ve vzorku 120 stránek) | celý web | doplnit: u fotek koučů jméno, u článků titulek |
| 9 | Avatar 100 px načítá obrázek 1024 px | výpisy koučů | zmenšeniny podle skutečné velikosti |
| 10 | 70 stránek má tři nadpisy H1, 1 stránka žádný | profily koučů | jeden H1 na stránku, zbytek H2 (vzhled se nezmění) |
| 11 | Chybí favicon (adresa vrací logo WordPressu) | celý web | doplnit ikonu z loga |
| 12 | Meta viewport bez `initial-scale=1` | celý web | doplnit |
| 13 | Odkaz přes webmail (Tiscali, Gmail), LinkedIn s mezerou v adrese, stará adresa ICF | 4 odkazy | opravit ručně |
| 14 | V sitemapě jsou prázdné stránky `/clickfunnels/` a `/clickfunnels/automaticky-vytvoreny-koncept/` | 2 adresy | přesměrovat na homepage, ze sitemapy vyřadit (schválená výjimka) |
| 15 | Prázdné indexovatelné archivy `/en/coach/`, `/en/course/` | 2 adresy | přesměrovat na české verze (schválená výjimka) |
| 16 | Web si protiřečí v úrovni akreditace: nadpisy říkají „ICF Level 3", ale patička na všech 323 stránkách, text na stránkách Naše kurzy, Kontakt a Talent Meeting a logo říkají „ICF Level 2" | celý web | texty sjednotit na **ICF Level 3** (rozhodnutí O10). Odznaky podle rozhodnutí O11: patička Level 1 + 2 + 3, Naše kurzy Level 1 + 2 |
| 17 | Patička uvádí „Copyright 2024" | celý web | rok generovat automaticky |
| 18 | Na mobilu přetéká text z kruhů v sekci výhod na homepage a titulky v kartách článků jsou oříznuté (ověřeno na snímku 390 px s písmem Gotham) | homepage | upravit velikost písma a výšku karet na mobilu |

Co se v první verzi záměrně nemění: texty, titulky, meta popisy, struktura stránek, vzhled. 94 stránek bez meta popisu a 99 titulků delších než 60 znaků jsou příležitost na později, ne součást přestavby.

---

## 5. Formuláře

Dnes 4 formuláře Contact Form 7:

| Formulář | Pole | Kde je | Kam chodí |
|---|---|---|---|
| Newsletter | e-mail | homepage, kontakt, profily koučů | e-mail správce webu |
| Startovací balíček | jméno, telefon, e-mail | Chci se stát koučem | web@coachville.eu |
| Popup formulář | jméno, telefon, e-mail | vyskakovací okno na všech stránkách | e-mail správce webu |
| Popup formulář, kouč | jméno, telefon, e-mail | profily koučů („Chci ukázku") | e-mail správce webu |

Nové řešení: jedna serverová funkce `/api/formular`, která ověří vstup, odfiltruje spam (skryté pole + časová kontrola, případně Cloudflare Turnstile místo reCAPTCHA), pošle e-mail přes Resend a volitelně založí kontakt v Ecomailu nebo lead v Pipedrive. Po odeslání vyšle do GTM událost se stejným názvem, jaký dnes posílá Contact Form 7, aby konverze v GTM a v Meta dál fungovaly.

Rozhodnuto (O1):

- Všechny čtyři formuláře pošlou oznámení na **web@coachville.eu** přes Resend (jméno, telefon, e-mail, typ formuláře, adresa stránky).
- Formulář Newsletter navíc přidá adresu do Ecomailu do seznamu **LEADY (id 1)**, na kterém běží automatizace **WARMUP** (id 51263). Před spuštěním ověřit na testovací adrese, že přidání přes API automatizaci opravdu spustí.
- Odesílací doména pro Resend: použít stejnou jako přípravný kurz, případně ověřit novou.

---

## 6. Měření a souhlas s cookies

- Převzít GTM `GTM-5X4KB967` včetně proměnných `pagePostType`, `pagePostType2`, `pagePostAuthor` v dataLayer (spouštěče v GTM na nich mohou záviset).
- Převzít Meta Pixel `884397061610419` (PageView).
- Dnes web nemá lištu souhlasu s cookies. Rozhodnuto (O6): doplnit **nenápadnou** lištu (malý pruh dole, tlačítka Přijmout a Odmítnout stejně velká, bez překrytí obsahu), napojenou na Consent Mode v2 v GTM. Stránka se zásadami ochrany osobních údajů se nepřidává. Upozornění: lišta souhlasu i formuláře sbírající jméno, telefon a e-mail obvykle potřebují odkaz na informace o zpracování údajů. Nejsem právník, doporučuji to nechat krátce posoudit; technicky lze stránku doplnit kdykoli později.
- Před přestavbou je potřeba audit kontejneru GTM (jaké značky a spouštěče v něm jsou), viz O2.

---

## 7. Plán na 30 dní

| Fáze | Termín | Výstup | Kritérium hotovo |
|---|---|---|---|
| 0. Analýza a zadání | 7. až 9. 12. | tento dokument, inventáře, stažená média | Aleš potvrdí otevřené otázky |
| 1. Kostra | 10. až 16. 12. | repozitář, Next.js, převzaté styly a písma, načítání obsahu, všechny trasy | kontrola parity: 100 % adres vrací správný stavový kód |
| 2. Šablony a funkce | 17. až 23. 12. | 11 šablon, formuláře, měření, SEO hlavičky, sitemapy, opravy z kap. 4 | parita titulků, popisů, kanonických adres; vizuální shoda na 22 referenčních stránkách |
| 3. Ladění na dočasné adrese | 27. 12. až 2. 1. | web na dočasné adrese (nejdřív adresa Vercelu, pak `novy.coachville.eu`; noindex, heslo), testy na mobilu, rychlost, přístupnost | seznam vad prázdný, Aleš odsouhlasí |
| 4. Přepnutí | 3. až 6. 1., až po výslovném souhlasu Aleše | změnu DNS provede Aleš (spravuje ji sám), sledování Search Console, WordPress zůstane 30 dní jako záloha na `stary.coachville.eu` (noindex) | 7 dní bez nárůstu chyb 404 v Search Console |

Návrat zpět: do 30 dní po přepnutí stačí vrátit DNS záznam na původní server.

---

## 8. Rizika

| Riziko | Dopad | Opatření |
|---|---|---|
| Ztráta pozic v Googlu po přepnutí | vysoký | URL kontrakt, kontrola parity, stejné sitemapy, sledování Search Console první 4 týdny |
| Písmo Montserrat místo Gothamu | nízký | Montserrat je o něco širší, dlouhé nadpisy verzálkami se mohou zalomit jinak. Kontrola na všech 22 referenčních stránkách, případně úprava prostrkání |
| Velikost repozitáře (275 MB médií) | nízký | GitHub i Vercel to unesou; pokud by build zpomaloval, média se přesunou do úložiště a adresy zůstanou díky přepisu |
| E-mail na doméně | vysoký | při změně DNS se mění jen záznam pro web (A/CNAME), MX záznamy se nesmí dotknout |
| Stránka `/nakupni-kosik/` (ClickFunnels) | nízký | už se nepoužívá (O4): přesměrovat 301 na homepage |
| Odkazy na `start.coachville.eu` (3 různé adresy, 8 odkazů, mimo jiné hlavní výzva na stránkách Kontakt, Koučovací výcvik a Koučovací certifikace) | střední | adresy dnes odpovídají kódem 200; po říjnové změně DNS ručně ověřit, že ukazují správný formulář |
| Neviditelný znak ve 3 adresách koučů | střední | samostatný test hned ve fázi 1 |
| Vánoce uprostřed plánu | střední | fáze 3 má rezervu, přepnutí až po Novém roce |

---

## 9. Rozhodnutí Aleše (7. 12. 2026)

| # | Otázka | Rozhodnutí |
|---|---|---|
| O1 | Kam chodí data z formulářů | oznámení na web@coachville.eu přes Resend; newsletter navíc do Ecomailu do warm-up sekvence (seznam LEADY, automatizace WARMUP) |
| O2 | Přístup do GTM a Search Console | Aleš dodá exporty podle návodu (export kontejneru GTM, přehledy Stránky a Odkazy ze Search Console) do složky `01-podklady/` |
| O3 | DNS | spravuje Aleš sám; nejdřív dočasná adresa, hlavní doména až po úplném odladění |
| O4 | `/nakupni-kosik/` | nepoužívá se, přesměrovat na homepage |
| O5 | Písmo | Montserrat místo Gothamu |
| O6 | Cookies a zásady | nenápadná lišta souhlasu ano, stránka se zásadami ne |
| O7 | Sociální sítě | Facebook `https://www.facebook.com/coachville.cz`, Instagram `https://www.instagram.com/coachville.cz/` (dohledáno, čeká na potvrzení); LinkedIn a YouTube dodá Aleš; ikona Twitter se odstraní, pokud Aleš neřekne jinak |
| O8 | Angličtina | čeština hlavní; angličtina připravená v kódu, neveřejná (kap. 2.4) |
| O9 | Repozitář | `ales-vrana/coachville-eu-web` |
| O10 | Akreditace | správně je ICF Level 3, všechny výskyty Level 2 nahradit |
| O11 | Odznaky ICF | škola má akreditaci Level 1, Level 2 i Level 3. **Patička:** všechny tři odznaky (Level 1, 2, 3) místo loga ACTP. **Stránka Naše kurzy:** odznaky Level 1 a Level 2 místo dnešního odznaku s číslicí 2. Soubory jsou v `public/img/icf/` |
| O12 | ACTP | nikde na webu se nesmí objevit, ani textem, ani logem. Dnes je v patičce (logo `footer-cert-4.png`, všechny stránky) a v textu jednoho profilu kouče (`/coach/dagmar-dreiseitelova-2/`, popis jejího vzdělání). Build obsahuje kontrolu, která selže, pokud se řetězec ACTP objeví v obsahu nebo v šablonách |

### Co ještě chybí k zahájení fáze 1

1. Prázdný repozitář `coachville-eu-web` na GitHubu (založí Aleš, nebo dá souhlas k založení).
2. Grafika odznaků ICF: dodáno 7. 12. (Level 1, 2, 3).
3. Adresy profilů na LinkedInu a YouTube.
4. Exporty z GTM a Search Console (nejsou podmínkou fáze 1, jsou podmínkou přepnutí).

---

## 10. Co je ve složce projektu

| Soubor nebo složka | Obsah |
|---|---|
| `00-CTI-ME-PRVNI.md` | rozcestník |
| `01-ZADANI-rebuild-coachville-eu.md` | tento dokument |
| `02-URL-KONTRAKT.md` | pravidla adres, přesměrování, výjimky, postup kontroly |
| `03-PANEL-EXPERTU.md` | otázky a odpovědi šesti expertů |
| `data/url-inventar.csv` | 398 adres: typ, stav, titulek, popis, kanonická adresa, robots, plán |
| `data/presmerovani.csv`, `data/vyjimky.csv` | 228 přesměrování a 47 schválených výjimek |
| `data/kouci.csv`, `clanky.csv`, `kurzy.csv`, `stitky.csv` | přehledy obsahu |
| `data/odkazy.csv` | 376 cílů odkazů se stavem a stránkami, kde jsou |
| `03-obsah-export/` | 210 souborů JSON (koučové, články, kurzy, stránky) |
| `05-html-snimek/` | uložené HTML všech 323 stránek ze 7. 12. 2026 + mapa adres |
| `04-screenshoty/` | 44 snímků (22 stránek, počítač a mobil) |
| `02-media-puvodni/` | přes 2 700 souborů, 275 MB (média, písma, ikony, styly šablony) ve stejné struktuře jako na webu |
| `06-skripty/` | skripty použité při analýze + `kontrola-url-parity.py` |
