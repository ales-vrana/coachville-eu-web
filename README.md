# coachville-eu-web

Nový web coachville.eu: přestavba z WordPressu na Next.js + Vercel.

Stav: fáze 0 hotová (analýza a zadání), fáze 1 (kostra webu) začíná.

## Kde co je

| Složka | Obsah |
|---|---|
| `docs/ZADANI.md` | zadání přestavby: architektura, šablony, plán, rozhodnutí |
| `docs/URL-KONTRAKT.md` | závazná pravidla adres (žádná adresa známá Googlu se nesmí změnit) |
| `docs/PANEL-EXPERTU.md` | otázky a odpovědi panelu expertů |
| `migrace/data/` | inventáře: 398 adres, přesměrování, výjimky, koučové, články, kurzy, odkazy |
| `migrace/obsah-export/` | obsah z WordPressu převedený do JSON (86 koučů, 100 článků, 12 kurzů, 12 stránek) |
| `migrace/sablona-puvodni/` | styly a skript původní šablony WordPressu |
| `migrace/skripty/kontrola-url-parity.py` | kontrola, že nový web má stejné adresy, titulky a přesměrování jako starý |

Média (275 MB) zatím nejsou v repozitáři. Přidají se do `public/wp-content/uploads/` ve fázi 1.

## Pravidla

1. Pole `slug` a `url` v hlavičce obsahu se nikdy nemění. Určují adresu, kterou zná Google.
2. Před přepnutím domény musí kontrola parity skončit s nulou chyb.
3. Čeština je hlavní jazyk. Angličtina je v kódu připravená, ale neveřejná.
