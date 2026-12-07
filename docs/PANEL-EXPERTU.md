# Panel expertů: otázky a odpovědi

Šest pohledů na přestavbu coachville.eu. U každé otázky je odpověď z dat (crawl, export, šablona) nebo doporučení. Co se nepodařilo ověřit, je označeno „OVĚŘIT".

## 1. Webdesign

**Z čeho se skládá vizuální styl?**
Čtyři barvy nesou celý web: zlatá `#bf933a` (39 výskytů ve stylech), tmavě modrá `#394a82` (36), bílá `#fff` (36), tyrkysová `#38c0c3` (18). Doplňkové: béžová `#e6dac6` a `#e7e3db`, světlejší modrá `#4d5e95`, šedá `#959aab`. Opakované motivy: hvězda na pozadí (SVG), elipsa kolem nadpisu, kulaté fotky se stínem, zlatý pruh „Neomezené opakování tréninku".

**Dá se vzhled převzít beze změny?**
Ano. Celý vzhled je v jednom souboru `custom.css` (2 984 řádků) a šablona nepoužívá žádný stavitel stránek. Převezme se celý soubor, třídy v HTML zůstanou stejné. Odhad shody po prvním nasazení: 90 až 95 %, zbytek jsou styly bloků WordPressu (sloupce, cover, tlačítka), které se doplní z `block-library/style.min.css`.

**Co na designu opravit hned, aniž by se změnil vzhled?**
Favicon chybí úplně. Hlavní obrázek na všech 12 kurzech se dnes nenačítá (stará IP adresa), takže hlavička kurzu je jen modrá plocha. Po opravě bude web vypadat lépe než dnes, bez zásahu do designu.

**Na co jsme při prohlížení narazili navíc?**
Web si protiřečí v úrovni akreditace. Hlavní nadpisy říkají „ICF Level 3", patička na každé stránce, logo a tři stránky říkají „ICF Level 2". Návštěvník, který porovnává školy, si toho všimne. Rozhodnutí je na Alešovi (O10).

**Co nechat na později?**
Sjednocení 13 různých bodů zlomu v CSS, redesign karet kurzů, tmavý režim. Nic z toho není podmínkou přestavby.

## 2. Programování

**Next.js, nebo Astro?**
Next.js. Astro by se na čistě obsahový web hodilo stejně dobře, ale Aleš už má na Next.js + Vercel dva projekty (poznej.coachville.eu, přípravný kurz). Jeden stack znamená sdílené komponenty a žádné nové učení.

**Jak uložit obsah, aby ho šlo upravovat přes Claude?**
Soubory Markdown s hlavičkou. V první verzi je tělo HTML z WordPressu (kvůli shodě vzhledu), nový obsah se píše v Markdownu. U koučů jsou klíčová pole (jméno, fotka, certifikace, štítky, rezervační odkaz) v hlavičce, takže změna odkazu nebo fotky je úprava jednoho řádku.

**Co se statickým webem nejde a dnes to funguje?**
1. Náhodné pořadí koučů: vyřeší zamíchání v prohlížeči.
2. Formuláře: serverová funkce.
3. Hledání `?s=`: dnes existuje, ale nikde v šabloně není odkaz ani pole pro hledání, proto se ruší.
4. Komentáře: na webu nejsou (0 stránek s formulářem komentářů).
5. AI chatbot (plugin AIPKit): v exportu je nastavený, ale na veřejném webu se nenačítá (0 stránek). Nepřenáší se.

**Jak zaručit, že se nerozbije žádná adresa?**
Tři pojistky: (1) build selže, pokud některá adresa z inventáře nemá stránku, (2) skript parity před přepnutím, (3) pole `slug` a `url` v hlavičce souboru se nikdy needitují, adresu neurčuje název souboru ani titulek.

**Kolik to je práce?**
11 šablon, 4 typy obsahu, 1 serverová funkce, 228 přesměrování generovaných z dat. Většina obsahu (210 položek) je už strojově převedená. Největší nejistota je doladění stylů bloků WordPressu.

## 3. WordPress

**Je export úplný?**
Skoro. Obsahuje všech 86 koučů, 100 článků, 12 kurzů, 12 stránek, 701 příloh, menu, formuláře, vlastní pole. Neobsahuje: texty sedmi stránek, které jsou natvrdo v šabloně (převzaty z živého HTML), nastavení Rank Math pro archivy, soubory médií (staženy zvlášť) a soubory šablony PHP.

**Co šablona dělá „potichu"?**
Náhodné řazení koučů. Vyskakovací formulář na každý odkaz `href="#"`. Srovnání výšek karet kurzů skriptem. Převod skupiny bloků s třídou `swiper` na posuvník. Vše popsáno v zadání, kap. 2.3.

**Co WordPress generuje sám a mohlo by se ztratit?**
Archivy (štítky, kategorie, autoři, levely, typy obsahu), stránkování, RSS, sitemapy, přesměrování starých slugů, přesměrování `?p=ID`, oprava velkých písmen a kategorie v adrese. Vše je v URL kontraktu. Celkem crawl + sondy našly 398 adres, z toho jen 218 je v sitemapě.

**Které pluginy potřebují náhradu?**
Rank Math (titulky, sitemapy, JSON-LD) → kód. Contact Form 7 → serverová funkce. Polylang → jedna anglická stránka natvrdo. ACF (3 pole: certifikace, délka, praxe) → hlavička souboru. ClickFunnels (1 stránka) → stránka s vloženým rámcem. Akismet, Code Snippets, Duplicate Post, Menu Image → bez náhrady. OVĚŘIT: plugin Code Snippets může obsahovat vlastní kód (například měřicí skripty); z exportu to nejde poznat, je potřeba nahlédnout do administrace.

**Co s koncepty a soukromými položkami?**
5 konceptů koučů (včetně vzorového profilu „VZOR / NEMAZAT"), 16 nezveřejněných článků, 6 kurzů. Nepřenáší se na web, ale zůstávají v exportu. Vzorový profil kouče se převede na šablonu `content/coaches/_VZOR.md`.

## 4. UX design

**Kudy dnes vede hlavní cesta návštěvníka?**
Tři výzvy k akci: krátká konzultace (Calendly), startovací balíček (formulář), vstupní formulář na `start.coachville.eu`. Problém: nejčastější výzva na blogu (56 článků) vede na neexistující Calendly účet. Blog je přitom největší část webu (100 ze 323 stránek).

**Co je rozbité z pohledu návštěvníka?**
1. 56 článků končí výzvou, která nefunguje.
2. Formuláře odesílají e-maily bez jména a telefonu (chyba v šabloně e-mailu, jistota asi 80 %, OVĚŘIT v doručené poště web@coachville.eu).
3. Ikony sociálních sítí vedou na úvodní stránky sítí.
4. Štítky u 10 koučů vedou na 404.
5. Tlačítko „Detail kurzu" na stránce kurzů vede na 404.

**Co funguje dobře a nesmí se ztratit?**
Náhodné střídání koučů. Jednotná struktura profilu kouče. Reference v posuvníku. Filtr blogu podle typu obsahu.

**Co navrhnout po spuštění (ne teď)?**
Filtr koučů podle zaměření (štítky dnes existují, ale nedá se podle nich filtrovat na stránce Naši kouči). Jedna hlavní výzva na konci článku místo zhruba 20 textových variant. Lepkavé tlačítko „Talent Meeting" na mobilu.

## 5. Typografie

**Jaké písmo web používá?**
Gotham ve váhách 100 až 900 (18 souborů woff2 přímo v šabloně), navíc rodiny pojmenované „Gotham Extra" a „Gotham Ultra". Stránky zároveň načítají Gotham z cizí služby cdnfonts.com přes nezabezpečené `http://`, což je zbytečné a prohlížeč to blokuje. V novém webu jen lokální soubory.

**Je to licenčně v pořádku?**
OVĚŘIT. Gotham je komerční písmo a pro web vyžaduje webovou licenci. Pokud ji CoachVille nemá, doporučená náhrada je Montserrat nebo Metropolis (volná písma se stejnou geometrickou stavbou). Rozdíl návštěvník téměř nepozná, ale je to změna vzhledu, proto rozhoduje Aleš.

**Jaká je velikostní škála?**
Nadpisy plynule přes `clamp()` (největší 3 až 5 rem). Text nejčastěji 0,8125 rem (13 px) a 0,875 rem (14 px). Nejmenší použité velikosti jsou 0,625 rem (10 px) a 0,6875 rem (11 px) v popiscích a patičce.

**Co je typograficky slabé?**
Základní text 13 až 14 px je na dnešní poměry malý, zvlášť na mobilu. Popisky 10 až 11 px jsou pod hranicí pohodlné čitelnosti. Nadpisy verzálkami fungují, ale u dlouhých titulků (homepage, sekce výhod) zabírají na mobilu celou obrazovku. V první verzi se nemění (podmínka „stejný vzhled"), doporučení pro druhou vlnu: text 16 px, minimum 12 px.

**Čeština?**
Ověřeno přímo v souborech písma (řezy Book a Bold, 345 znaků): obsahují všechny české i slovenské znaky s diakritikou (včetně ľ, ĺ, ŕ, ô, ä). V souborech je uveden držitel práv Hoefler & Frere-Jones.

## 6. Mobilní optimalizace

**Je web responzivní?**
Ano, hlavní bod zlomu je 767 px (17 pravidel), dalších 12 bodů zlomu řeší jednotlivé sekce. Mobilní menu je samostatné.

**Co je na mobilu špatně?**
1. Meta viewport je `width=device-width` bez `initial-scale=1`.
2. Obrázky: avatar kouče 100 px stahuje soubor 1024 px. Na stránce Naši kouči je to 27 fotek, na mobilních datech zbytečné megabajty.
3. Na každé stránce se načítá reCAPTCHA, skript ClickFunnels (`cfpop.js`), ikony administrace (dashicons), emoji skript a Swiper z cizí CDN. Nic z toho mobil nepotřebuje k prvnímu zobrazení.
4. Stránka Naši kouči je na mobilu vysoká přes 18 000 px (27 karet pod sebou).
5. Na snímku 390 px s původním písmem: text v kruzích sekce výhod na homepage přetéká a je oříznutý, titulky v kartách článků jsou useknuté a karty se překrývají, nadpis „Koučování s ověřenou metodikou" leží přes fotku (to poslední může být záměr). Na skutečném telefonu potvrdit.

**Co přestavba zlepší sama o sobě?**
Statické HTML z CDN místo PHP, obrázky ve správné velikosti a moderním formátu, písma a skripty z vlastní domény, žádné skripty pluginů. Rychlost dnes nebyla změřena (měřicí nástroje nejsou z pracovního prostředí dostupné). Ve fázi 2 se změří PageSpeed dnešního webu jako výchozí stav a po nasazení se porovná. Cíl: mobilní skóre výkonu nad 90.

**Co hlídat?**
Posuvníky na dotyk, vyskakovací formulář na malé výšce obrazovky, vložené Calendly na stránce Talent Meeting, videa Vimeo (18 stránek) načítat až po kliknutí.

## Shrnutí panelu

1. Přestavba je proveditelná za 30 dní, protože šablona je malá a obsah má jednotnou strukturu.
2. Největší riziko není technické, ale SEO: proto URL kontrakt a kontrola parity jako brána.
3. Přestavba opraví 18 chyb, z toho dvě stojí leady už dnes (Calendly na 56 článcích, neúplné e-maily z formulářů). Calendly odkaz má smysl opravit ve WordPressu hned, nečekat měsíc.
4. Dvě věci jsou mimo kód a rozhoduje je Aleš: licence písma a souhlas s cookies.
