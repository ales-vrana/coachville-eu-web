# Změny provedené na živém WordPressu po datu exportu

Export obsahu a uložené HTML jsou ze 7. 12. 2026. Vše, co se na starém webu změnilo později, je tady, aby se to při přestavbě neztratilo. Nový web musí obsahovat stav PO těchto změnách.

## 7. 12. 2026

| Změna | Kde | Původně | Nově |
|---|---|---|---|
| Odkaz na Calendly | 56 zveřejněných článků + 1 koncept | `calendly.com/cveurope1/jak-zacit-s-koucovanim-1` | `calendly.com/cveurope/jak-zacit-s-koucovanim-1` |

## 12. 12. 2026

| Změna | Kde | Původně | Nově |
|---|---|---|---|
| Větší písmo | Vzhled → Přizpůsobit → Vlastní CSS, blok „Citelnost" | 10 až 14 px | 13 až 16 px (viz `migrace/sablona-puvodni/vlastni-css-2026-12-12.css`) |
| Copyright | `footer.php` | `Copyright <?php the_time('Y'); ?> Coachville Europe` | `Copyright 2026/2027 Coachville Europe`, průhlednost 0,75 místo 0,4 |
| Akreditace v zápatí | `footer.php` | `Level 2 - Coachville Center for Coaching Mastery` | `Level 3 - Coachville Center for Coaching Mastery` |
| Telefon v zápatí | `footer.php` | nebyl | `Tel.: +420 734 690 487` (odkaz `tel:+420734690487`) pod řádkem o akreditaci |
| Telefon na stránce Kontakt | `page-kontakt.php` | nebyl | `+420 734 690 487` nad e-mailem info@coachville.eu; odkazy ve sloupci pod sebou |
| Akreditace na stránce Kontakt | `page-kontakt.php`, 2 místa | `ICF Level 2` | `ICF Level 3` |
| Nadpis na homepage | `front-page.php` | `Máme pevné základy aneb přes 23 let školy Coachville` | `Máme pevné základy aneb přes 25 let výcviku Coachville` |
| Větší odstavce | Vlastní CSS, blok „Vetsi odstavce" | 18 px (na mobilu 16 px): citát v sekci Metodika na homepage, `p.larger` (Naši kouči, Naše kurzy, Chci se stát koučem), zvýrazněný blok na stránkách kurzů, nadpisy H2 v článcích | 21 px (na mobilu 19 px) |
| Hlavní nadpis homepage (H1) | `front-page.php` | `Jediná škola v ČR/SK s nejvyšší úrovní ICF akreditace Level 3` | nejdřív `Výcvik koučů s akreditacemi ICF Level 1, 2, 3`, pak `Koučovací výcvik s ICF Level 3 akreditací, příprava na ACC, PCC, MCC`, finálně na tři řádky: `Koučovací výcvik` / `ICF Level 1+2+3 akreditace,` / `příprava na ICF ACC, PCC, MCC` (zalomení natvrdo, na mobilu volně; menší písmo, Vlastní CSS blok „Homepage nadpis") |
| Tlačítko v hlavním menu | menu „Hlavní menu", položka č. 6, třída `menu-cta` | nebylo | `Přípravný kurz zdarma` → `https://start.coachville.eu`, tyrkysové tlačítko (Vlastní CSS, blok „Tlacitko v menu") |
| Tři kroky na stránce Chci se stát koučem | `page-chci-se-stat-koucem.php`, blok `only-steps` | `Nastuduj bezplatný startovací balíček` / `Polož nám dotazy, které tě napadnou` / `Přihlaš se a začni novou životní cestu` | `Nastuduj si přípravný kurz zdarma` / `Zúčastni se výběrového řízení` / `Začni novou kariérní cestu` (tučně první slova: Nastuduj si, Zúčastni se, Začni) |
| Level 1: neindexovat | stránka `/level-1/` (id 159), Rank Math, pole robots | `follow, index, max-snippet:-1, ...` | `noindex, follow`. Platí pro Google, Bing i vyhledávání ChatGPT (OpenAI uvádí značku noindex jako způsob, jak stránku z výsledků vyřadit; robot ji musí smět načíst, proto není blokovaná v robots.txt). Sitemapa `page-sitemap.xml` je uložená v mezipaměti a stránku 12. 12. ve 13:21 ještě obsahovala. Na novém webu: `/level-1/` ponechat s `noindex` a mimo sitemapu. |
| Level 1: box s cenou | stránka `/level-1/` (id 159), obsah stránky; předchozí znění je v revizích WordPressu (revize 231) | karta „Balíček Level 1 komplet": 4 týdny, 50 hodin praxe, „Běžná cena za všechny kurzy 314 980 Kč", „Naše cena 254 980 Kč včetně DPH", „Ušetříte 33%", tlačítko „Mám zájem" (odkaz `#`) | celá karta odebrána. Na stránce zůstává jen zmínka „Možnost postupného splácení 2.000,- Kč měsíčně" v poznámce u Metody Život jako hra 1. Export ze 7. 12. kartu ještě obsahuje, na nový web ji nepřenášet. |
| Sekce newsletteru: formulář | Contact Form 7, formulář „Newsletter" (id 196) | `[email* your-email placeholder "Zadejte váš email"][submit]` | `[email* your-email placeholder "Zadej email"][submit "Chci více informací"]` |
| Sekce newsletteru: obecné stránky | `page.php` (Zkušenosti, Koučovací výcvik, Level 1 a další stránky s výchozí šablonou) | natvrdo vepsaný formulář bez funkce (`<form id="newsletter__homepage" action="post">`), e-mail se nikam neodeslal | skutečný formulář Newsletter přes `do_shortcode`, stejně jako na homepage a Kontaktu |
| Sekce newsletteru: vzhled | Vlastní CSS, blok „Newsletter sekce" | zlatá šipka 74 × 74 px místo tlačítka; pravé tlačítko průhledné s tenkým bílým rámečkem a ikonou telefonu | pod polem tmavě modré tlačítko „Chci více informací" přes celou šířku; pravé tlačítko bílé s tmavě modrým tučným textem; ikona formuláře u odkazů na vstupní formulář, ikona telefonu u telefonu a konzultace |
| **Nová stránka Zkušenosti** | stránka WordPressu id 3304, adresa `/zkusenosti/`, výchozí šablona; obsah je jeden blok HTML (styl, 333 referencí, skript), kopie v `migrace/obsah-novy/zkusenosti-obsah.html` | neexistovala | záhlaví „Zkušenosti / Co o výcviku Coachville říkají naši studenti" (obrázek `blog-hero.jpg`), nadpis „Reference našich studentů. Co napsali o tréninku CoachVille?", věta o ověření, karta s referencemi (šipky, počitadlo 1 / 333, ukazatel postupu, klávesnice, tažení prstem), tlačítko na Calendly. Reference převzaty 12. 12. 2026 z poznej.coachville.eu/zkusenosti-koucu (333 kusů, 04/2023 až 09/2026). Všech 333 je v HTML stránky, bez skriptu se zobrazí pod sebou. **Nová adresa: doplnit do URL kontraktu.** |
| Zkušenosti: pořadí referencí | stránka id 3304, kopie `migrace/obsah-novy/zkusenosti-obsah.html` | pořadí jako ve zdroji; 37 lidí má 2 až 4 reference a některé šly blízko po sobě (Andrea Djurevska na pozicích 1, 21, 156, 176) | reference jedné osoby jsou rozmístěné rovnoměrně po celém kruhu: 4 reference po 83, 3 po 111, 2 po 165 až 167 (počítáno i přes přechod 333 → 1). Žádný text nebyl smazán ani upraven, všech 333 zůstává. Na novém webu toto rozmístění počítat při sestavení, ne ručně. |
| Menu: Zkušenosti | „Hlavní menu", položka id 3305 | Blog, Kontakt, tlačítko | Blog, **Zkušenosti**, Kontakt, tlačítko (pořadí 5, Kontakt 6, tlačítko 7) |
| Záhlaví pro 7 položek | Vlastní CSS, blok „Menu se 7 polozkami" | se sedmi položkami se na širokých obrazovkách mačkalo logo | logo se nezmenšuje; menu 15 px nad 1300 px, 13 px do 1300 px, 12 px do 1180 px; pod 1000 px menší logo; mobilní menu beze změny |
| Naši kouči: skok po stránkování | `page-nasi-kouci.php` | po kliknutí na číslo strany nebo „Další" začínala nová strana úplně nahoře | sekce má `id="kouci"`, odkazy stránkování končí `#kouci` (`'add_fragment' => '#kouci'`), nová strana se otevře rovnou u sekce „Kouči a lektoři". Adresy stran se nemění, kotva není součástí URL pro vyhledávače. |
| Naši kouči: úvodní odstavec | `page-nasi-kouci.php`, `p.larger` | `Cesta každého kouče začíná jeho vlastní hrou. Jak bys mohl učit vyhrávat ostatní, kdybys sám nebyl hráčem? Metoda Život Jako Hra je akreditovaný výcvik profesionálních koučů, který dává strukturu koučovací konverzaci.` | `Každý kouč na této stránce absolvuje dlouhodobý ICF akreditovaný výcvik. Rezervuj si ukázkové setkání s několika kouči a vyber si, kdo ti sedne nejlépe. Ukázkové setkání je zdarma.` |
| Stránkování (Naši kouči) | Vlastní CSS, blok „Strankovani" | holý černý text 16 px bez stylu, klikací plocha 10 × 20 px | kulatá tlačítka 54 px (mobil 48 px), aktuální strana tmavě modrá, „Další »" a „« Předchozí" tyrkysové (na mobilu přes celou šířku), nad tím nadpis „Další kouči na dalších stranách" |
| Naši kouči: pořadí | `page-nasi-kouci.php` | `'orderby' => 'rand'`, míchání při každém načtení, strany se překrývaly (10 z 27 koučů na straně 2 bylo i na straně 1) | `'orderby' => 'RAND(' . date('Ymd') . ')'`, míchá se jednou denně; ověřeno: 4 strany = 85 koučů, každý právě jednou |
| Naši kouči: počet | `page-nasi-kouci.php`, nový řádek `p.coaches-count` pod nadpisem H2 | nebylo | `Strana 1 ze 4` (čísla se počítají sama z dotazu). Počet koučů se na přání nezobrazuje. |
| Naše kurzy: čitelnost | Vlastní CSS, blok „Nase kurzy: citelnost" | kroky „Jak s námi začít studovat?" 16 px / řádkování 1,35; text o akreditaci 16 px; popis kurzu v kartě 16 px světle modrý (#B7C4EF); štítky týdny a praxe 13 px tyrkysové (kontrast 3,84 : 1); „Více informací" 16 px tenké; výška popisu karty pevná ze skriptu | kroky a text o akreditaci 19 px / 1,6 (mobil 18 px); popis v kartě 18 px / 1,55, barva #E3E9FA (mobil 17 px); štítky 16 px, barva #E3E9FA (kontrast 7 : 1); „Více informací" 19 px tučně; název kurzu zůstal 24 px (mobil 22 px); výška názvu a popisu pružná, odkaz vždy u spodního okraje karty |
| Naše kurzy: krok 4 | `page-nase-kurzy.php` | mezi „bude tě to bavit." a „Postupně" řada mezer (falešné odsazení) | běžné zalomení řádku `<br>` |
| Naše kurzy: text o akreditaci | `page-nase-kurzy.php`, `span.larger` v sekci `kurzy` | `Jsme ICF Level 2 akreditovaným programem` ... `Naše kouče připravujeme k získání mezinárodních certifikací ICF ACC a ICF PCC.` | `Jsme ICF Level 1+2+3 akreditovaným programem` / `Coachville Center for Coaching Mastery` / `Jsme nejpraktičtější koučovací výcvik s tradicí od roku 2001` / `Připravujeme k získání mezinárodních certifikací ICF ACC, PCC, MCC. Máme kompletní systém pro budování mistrovské koučovací praxe.` |
| Naše kurzy: odznaky | `page-nase-kurzy.php` + knihovna médií (id 3295, 3296, 3297) | jeden obrázek `uploads/2024/03/ICF-Level2-small.png` | tři odznaky Level 1, 2, 3 vedle sebe: `uploads/2026/12/icf-level-{1,2,3}-300.png`, zobrazené 150 px (na mobilu 26 % šířky), styl přímo u obrázků. Pozor: rozhodnutí O11 počítalo na této stránce jen s Level 1 a 2, platí novější pokyn, všechny tři. |
| Kontakt bez mapy | Vlastní CSS, blok „Kontakt bez mapy" | v záhlaví stránky Kontakt tmavý obrázek mapy (`kontakt-hero.jpg`), bílý nadpis, modrá karta překrývala mapu | obrázek skrytý, bílé pozadí, nadpis tmavě modrý (#394A82), karta pod nadpisem bez překryvu; na novém webu obrázek mapy vůbec nepoužívat |
| Tlačítko na stránce Kontakt | `page-kontakt.php` | `Chcete začít? klikněte zde` | `Rezervujte si hovor se studijním oddělením zde` (odkaz beze změny: calendly.com/cveurope/jak-zacit-s-koucovanim-1; na mobilu se text láme na dva řádky) |
| Nadpis pod třemi kroky (Chci se stát koučem) | `page-chci-se-stat-koucem.php`, H2 | `U nás je vzdělávání zábavné, startovací balíček tě přivede do světa koučování a ukáže ti příležitost.` | `Přípravný kurz je tvůj první krok - získáš kompletní informace, jak to u nás probíhá.` |

## Formulář Newsletter → Ecomail (12. 12. 2026)

- Formulář Newsletter (Contact Form 7, id 196; homepage, Kontakt, profily koučů) posílá data přes plugin „CF7 to Webhook" na Zapier.
- Původní adresa webhooku (starý Zap, končí `b8k68f0`) zůstala, přidána druhá: nový Zapier workflow „Web coachville.eu - newsletter formulář -> Ecomail WARMUP" (id `01a269af-b0bd-7aee-b340-3e11cdce6fe5`).
- Workflow přidá e-mail do Ecomailu do seznamu LEADY (id 1) s `trigger_autoresponders: true`, `update_existing: true`, `resubscribe: false`. Novému kontaktu se spustí automatizace WARMUP (id 51263, spouštěč „nový kontakt v seznamu").
- Ověřeno 12. 12.: odeslání z živého formuláře → běh workflow → kontakt v Ecomailu → záznam spuštění WARMUP. Testovací kontakt: web@coachville.eu.
- Formulář neposílá oznámení e-mailem (v pluginu je vypnuté „send mail").
- Na novém webu: stejné chování zajistí serverová funkce formuláře (zadání, kap. 5); do té doby lze volat stejný webhook.

## Zjištění při úpravách

- **WordPress při zobrazení potichu přepisuje texty.** V obsahu stránky mění spojovník s mezerami na pomlčku, tři tečky na výpustku, rovné uvozovky na oblé a `:D` nebo `:-)` na obrázkové smajlíky. U referencí na stránce Zkušenosti to měnilo doslovné znění. Tyto znaky jsou proto v obsahu zapsané číselnými entitami (`&#45;`, `&#58;`, `&#46;` ...). Ověřeno 12. 12.: všech 333 textů, jmen a dat na živé stránce se shoduje se zdrojem znak po znaku. Nový web tyto úpravy dělat nesmí.

- **Pozor na ukládání formuláře Newsletter přes REST API.** Plugin „CF7 to Webhook" si při každém uložení formuláře čte své nastavení z odeslaných polí. Když v požadavku chybí, vypne se odesílání na webhook (`activate` = 0). Stalo se 12. 12. ve 12:13, opraveno do minuty, ověřeno během workflow v Zapieru. Při uložení přes REST vždy poslat i `ctz-webhook-activate=1` a `ctz-webhook-hook-url`. Uložení v administraci WordPressu tímto netrpí.

- Certifikační loga v zápatí (ACC, PCC, Prism, ACTP) jsou v `footer.php` zakomentovaná, na webu se tedy **nezobrazují**. Dřívější údaj v zadání, že je logo ACTP vidět na všech stránkách, byl chybný: obrázky byly jen v komentáři HTML.
- Rok v copyrightu se bral z data stránky, ne z aktuálního roku, proto ukazoval různé roky.
- Sociální ikony v zápatí jsou běžné menu WordPressu („Social Menu"), adresy jdou změnit ve Vzhled → Menu.
- Na stránce Naše kurzy zůstává „ICF Level 2" už jen v úvodním odstavci („Coachville je ICF Level 2 akreditovaný výcvik...", `page-nase-kurzy.php`), na stránce Talent Meeting dvakrát.
- Skript šablony (`script.js`) nastavuje kartám kurzů pevnou výšku popisu při načtení stránky a při změně šířky okna ji nepřepočítá. Na novém webu řešit rozložením (flex), ne skriptem.
- V kroku 4 sekce „Jak s námi začít studovat?" je v textu řada pevných mezer před slovem „Postupně" (dělá falešné odsazení).

## Jak změny vrátit

- Písmo a tlačítko: smazat příslušný blok ve Vlastním CSS (bloky jsou ohraničené komentáři).
- Texty: Vzhled → Editor souborů šablony, vrátit původní znění z tabulky výše.
- Položka menu: Vzhled → Menu → Hlavní menu → odstranit „Přípravný kurz zdarma".
