# Testy

- `playthrough.py` prejde celú hru v headless prehliadači z lokálneho súboru.
- `hygiena.py` skontroluje súbory a commity pred zverejnením.

## Verzie: playthrough.py

| Verzia | Dátum | Zmeny |
|--------|------------|-------|
| v1.0 | 2026-12-09 | Prvé vydanie: 14 misií, žiarovka, zbierka pascí, bonusová hra, režim pre vývojárov, Začať odznova, kontrola siete. |

## Požiadavky

Python 3 a balík Playwright s prehliadačom Chromium. Inštalácia sťahuje
z internetu, preto ju treba vopred schváliť:

```bash
pip install playwright
playwright install chromium
```

Ak je v systéme Chrome, stačí balík a premenná `CHROME_PATH`.

## Spustenie

```bash
python3 tests/playthrough.py
CHROME_PATH=/cesta/k/chrome python3 tests/playthrough.py internetovy-trener-v8.html
```

Bez argumentu sa testuje najvyššia verzia v koreni repozitára. Test skončí
s kódom 1 pri chybe skriptu alebo pri akejkoľvek sieťovej požiadavke stránky.

## Poznámky

- Časovače (žiarovka, odpočet reklamy) riadi test cez `page.clock`.
- Blikajúce tlačidlá sa klikajú s `force=True`, inak ich Playwright
  považuje za nestabilné.
- Zámena tlačidla "Vrátiť čas" je náhodná; pomocná funkcia `rw()` rieši
  obe možnosti.
- Pri novej misii doplniť jej prechod a aspoň jednu zlú odpoveď.

## Kontrola hygieny: hygiena.py

| Verzia | Dátum | Zmeny |
|--------|------------|-------|
| v1.0 | 2026-12-10 | Prvé vydanie: kontrola obsahu súborov a metadát commitov. |

Repozitár je verejný, preto sa kontrola spúšťa pred každým commitom a PR.
Skript nič neinštaluje ani nesťahuje (štandardná knižnica a `git`).

```bash
python3 tests/hygiena.py
python3 tests/hygiena.py --all
```

Bez prepínača sa kontrolujú súbory a commity, ktoré ešte nie sú v
`origin/main`. S `--all` sa kontroluje celá história všetkých vetiev.

Čo sa hľadá:

- v súboroch: dlhá pomlčka, neviditeľné znaky, e-maily mimo `.example`,
  IP a MAC adresy, cesty s menom používateľa, súkromné kľúče, tokeny,
  priradenia hesiel a odkazy na session;
- v commitoch: autor alebo committer, ktorým je nástroj, adresa iná než
  noreply adresa GitHubu, riadky pripisujúce autorstvo nástroju.

Kód 1 znamená nález. Pri náleze sa necommituje ani nepushuje, kým ho
neposúdi človek. Skript hľadá vzory a významu textu nerozumie, preto
nové súbory treba pred commitom aj prečítať.
