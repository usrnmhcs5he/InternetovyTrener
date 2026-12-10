# Vydanie a správa repozitára: odkazy na jedno kliknutie

Odkazy otvárajú stránky GitHubu s predvyplnenými údajmi. Nič sa nevykoná,
kým sa na stránke nepotvrdí tlačidlom. Treba byť prihlásený ako vlastník
repozitára.

## Vydanie aktuálnej verzie (značka + release)

Značka (tag) sa na GitHube vytvára spolu s vydaním, samostatné tlačidlo na
značku web nemá.

1. Zlúčiť zmeny do `main` (odkaz v časti Pull requesty).
2. Otvoriť predvyplnený formulár:
   [Nové vydanie v8.0](https://github.com/usrnmhcs5he/InternetovyTrener/releases/new?tag=v8.0&title=Internetov%C3%BD%20tr%C3%A9ner%20v8.0)
3. Skontrolovať, že pri značke `v8.0` je cieľ `main` a že značka je označená
   ako nová (vytvorí sa pri zverejnení).
4. Do popisu skopírovať riadok verzie z tabuľky v sekcii Verzia v
   `README.md`.
5. Do poľa s prílohami pretiahnuť súbor `internetovy-trener-v8.html`
   (dôvod: návštevník si stiahne jeden súbor bez celého repozitára).
6. Potvrdiť tlačidlom Publish release.

Pri každej novej verzii hry sa číslo v odkaze v kroku 2 a názvy v krokoch
3 a 5 upravia v tom istom commite ako zmena verzie.

## Vydania a značky

- [Zoznam vydaní](https://github.com/usrnmhcs5he/InternetovyTrener/releases)
- [Zoznam značiek](https://github.com/usrnmhcs5he/InternetovyTrener/tags)
  (značka sa tu dá aj zmazať)
- [Nové vydanie s prázdnym formulárom](https://github.com/usrnmhcs5he/InternetovyTrener/releases/new)

## Pull requesty a vetvy

- [Otvorené pull requesty](https://github.com/usrnmhcs5he/InternetovyTrener/pulls)
- [Nový pull request (výber vetvy)](https://github.com/usrnmhcs5he/InternetovyTrener/compare)
- [Vetvy](https://github.com/usrnmhcs5he/InternetovyTrener/branches)
  (zmazanie zlúčených vetiev)
- [História commitov v main](https://github.com/usrnmhcs5he/InternetovyTrener/commits/main)
  (kontrola autora pri každom commite)

## Nastavenia repozitára

- [Všeobecné](https://github.com/usrnmhcs5he/InternetovyTrener/settings)
  (popis, funkcie, spôsoby zlučovania)
- [Pravidlá vetiev a značiek](https://github.com/usrnmhcs5he/InternetovyTrener/settings/rules)
- [Bezpečnosť a analýza kódu](https://github.com/usrnmhcs5he/InternetovyTrener/settings/security_analysis)
- [Actions](https://github.com/usrnmhcs5he/InternetovyTrener/settings/actions)
- [Pages](https://github.com/usrnmhcs5he/InternetovyTrener/settings/pages)
- [Súkromie e-mailu v účte](https://github.com/settings/emails)
