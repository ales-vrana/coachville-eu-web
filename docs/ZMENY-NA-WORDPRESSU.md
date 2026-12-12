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

- Certifikační loga v zápatí (ACC, PCC, Prism, ACTP) jsou v `footer.php` zakomentovaná, na webu se tedy **nezobrazují**. Dřívější údaj v zadání, že je logo ACTP vidět na všech stránkách, byl chybný: obrázky byly jen v komentáři HTML.
- Rok v copyrightu se bral z data stránky, ne z aktuálního roku, proto ukazoval různé roky.
- Sociální ikony v zápatí jsou běžné menu WordPressu („Social Menu"), adresy jdou změnit ve Vzhled → Menu.
- Na stránce Naše kurzy zůstává „ICF Level 2" ve dvou větách (`page-nase-kurzy.php`), na stránce Talent Meeting také dvakrát.

## Jak změny vrátit

- Písmo a tlačítko: smazat příslušný blok ve Vlastním CSS (bloky jsou ohraničené komentáři).
- Texty: Vzhled → Editor souborů šablony, vrátit původní znění z tabulky výše.
- Položka menu: Vzhled → Menu → Hlavní menu → odstranit „Přípravný kurz zdarma".
