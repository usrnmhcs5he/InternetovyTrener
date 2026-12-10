<div align="center">

# 🦉 Internetový tréner

**Hra o bezpečnom surfovaní pre deti okolo 10 rokov: bežné úlohy v nakreslenom prehliadači, v ktorých sa stránky občas pokúsia dieťa nachytať.**

![Verzia](https://img.shields.io/badge/verzia-v8.0-2EA44F)
![Misie](https://img.shields.io/badge/misie-14-5391FE)
![HTML](https://img.shields.io/badge/HTML-jeden%20s%C3%BAbor-E34F26?logo=html5&logoColor=white)
![Sieť](https://img.shields.io/badge/sie%C5%A5-%C5%BEiadna-brightgreen)
![CSP](https://img.shields.io/badge/CSP-default--src%20%27none%27-brightgreen)
![Jazyk](https://img.shields.io/badge/jazyk-sloven%C4%8Dina-blue)
![Licencia](https://img.shields.io/badge/licencia-MIT-blue)

</div>

Dieťa plní bežné úlohy (hľadanie, rolovanie, uloženie obrázka pravým klikom) a pri tom rozhoduje o povoleniach, odkazoch a správach. Po chybe nasleduje krátka animácia následku a návrat v čase, bez trestu.

---

## 📁 Súbory

| Súbor | Účel |
|---|---|
| `internetovy-trener-v8.html` | Hra, jeden súbor, verzia 8.0 |
| [`docs/ROZHODNUTIA.md`](docs/ROZHODNUTIA.md) | Rozhodnutia o návrhu, ich dôvody a stav overenia tvrdení |
| [`docs/BACKLOG.md`](docs/BACKLOG.md) | Otvorené úlohy a nápady |
| [`docs/VYDANIE.md`](docs/VYDANIE.md) | Odkazy na vydanie so značkou, pull requesty a nastavenia repozitára |
| `tests/playthrough.py` v1.0 | Automatický prechod všetkými misiami (Playwright) |
| `tests/hygiena.py` v1.0 | Kontrola hygieny súborov a commitov pred zverejnením |
| [`tests/README.md`](tests/README.md) | Požiadavky a spustenie testov |
| `CLAUDE.md` | Pravidlá projektu pre prácu v Claude Code |

## 🚀 Spustenie

Otvoriť `internetovy-trener-v8.html` v prehliadači na počítači (dvojklik).
Jeden súbor, bez inštalácie, bez internetu. Názov súboru nesie číslo verzie
(`-vX`). Určené pre počítač s myšou
(pravý klik; na Macu aj Ctrl + klik).

## 🔒 Bezpečnostný návrh

- Hra nepoužíva žiadne skutočné API prehliadača pre polohu, mikrofón, kameru,
  súbory, notifikácie ani sieť. Všetky výzvy sú nakreslené prvky stránky.
- Meta CSP `default-src 'none'` blokuje akúkoľvek sieťovú požiadavku
  (povolený je len inline štýl a skript a `data:` obrázky).
- Žiadne externé zdroje: obrázky a animácie sú inline SVG, písmo je systémové.
- Ukladá sa iba postup hry (hviezdičky, odznaky) do `localStorage`; ak to
  prehliadač pri lokálnom súbore nedovolí, postup platí len do zatvorenia karty.
- Vlastné kontextové menu sa zobrazuje iba na obrázku vo vnútri nakresleného
  prehliadača; inde funguje pravý klik normálne.
- Falošné adresy používajú rezervovanú doménu `.example`.
- Názvy prehliadačov sa striedajú ako text s farebnou bodkou, bez ich log.

## 🎯 Misie

| Misia | Bežná úloha | Skryté rozhodnutia |
|-------|-------------|--------------------|
| Obrázok do projektu | nájsť stránku, uložiť obrázok pravým klikom | reklama vo výsledkoch, zbytočná žiadosť o polohu, „OK na všetko“, falošné tlačidlo Stiahnuť |
| Počasie na výlet | zistiť predpoveď na sobotu | zmysluplná žiadosť o polohu (obe voľby sú správne), upozornenia, falošná výhra s formulárom |
| Úlohy zo školy | otvoriť odkaz od spolužiaka, prihlásiť sa do žiackej knižky | adresa s preklepom (falošné prihlásenie), falošný výsledok hľadania |
| Nový kamarát | odpovedať v triednej skupine | žiadosť od neznámeho, kamarátka pýta heslo, posmešky v skupine (správa sa nedá vziať späť) |
| Dobré heslo | založiť si účet v hre | slabé heslo, rovnaké heslo na dvoch miestach, uloženie hesla na spoločnom počítači |
| Školský účet | práca so školským diskom a triednym tímom | súkromné fotky na školskom účte, odkaz „pre kohokoľvek“, kto vidí triedny tím, prihlásenie do hry školským účtom |
| Zmazať sa nedá? | zmazať omylom poslanú fotku | preposlaná kópia, vyhodenie zo skupiny, „pošlem a potom zmažem“ |
| Keď to nie je sranda | reagovať na škaredé správy | odpovedať, zmazať dôkazy, mlčať, čakať, pridať sa ako divák |
| Videohovor | zavolať babke cez videohovor | kamera pre kvíz, ktorý ju nepotrebuje; červená bodka nahrávania na karte |
| Podozrivý súbor | stiahnuť nahrávku koledy | súbor `koleda.mp3.exe`, falošné „vírus nájdený“, výzva na inštaláciu |
| Nákupy v hre | zahrať level | ponuka s časovačom, tajomná truhlica, „diamanty zadarmo“ za heslo |
| Múdry robot | opýtať sa AI pomocníka na úlohu | sebaisto nesprávna odpoveď, žiadosť o osobné údaje, robot ako „najlepší kamarát“ |
| Hra alebo reklama? | zahrať si minihru so žabkou, ktorú preruší reklama s odpočtom | platba za vypnutie reklám, pozeranie reklám dookola (správne: vypnúť a povedať dospelému, nech hru overí), séria dní, nekonečné videá |
| Moja adresa | zapojiť sa do súťaže | hlavný alebo školský e-mail pre súťaž (správne: adresa na registrácie od dospelého), strašiaci e-mail s odkazom |

Domov tvorí mriežka okienok bez čísel (počet sa prispôsobuje počtu misií). Otvárajú sa postupne po splnení
predchádzajúceho; splnené okienko sa dá hrať znova. Posledné okienko je
Veľká misia (pripravuje sa).

Mená spolužiakov sa pri každom spustení misie vyberajú náhodne zo zoznamov
`GIRLS` a `BOYS`. V textoch sa používajú značky `{A}` (kamarátka), `{B}`
(kamarát), `{R}` (spolužiak) s pádmi `{B:d}` (datív) a `{B:g}`
(genitív/akuzatív).

Misia o kyberšikane končí odkazom na Linku detskej istoty (116 111).

Chat je vymyslená aplikácia „Správy“; odpovede sa vyberajú z tlačidiel, nič sa nepíše.

## 💡 Nápoveď, zbierka pascí a opakovanie

- **Žiarovka** vedľa zadania sa 20 sekúnd nabíja, potom bliká a po kliknutí
  ukáže nápoveď (pole `hint`, inak `ask`). Po chybe je pripravená za 3 sekundy.
  Čas je v konštante `HINT_MS`.
- **Zbierka pascí:** každá prvýkrát objavená zlá odpoveď alebo pasca sa
  započíta do teplomera. Pri 60 % sa odomkne bonusová hra „Lovec pascí“
  (10 kariet, triedenie „V pohode“ / „Pasca“, bez časového limitu).
  Hviezdičky sa skúšaním nezhoršia, platí najlepší pokus.
- **Odmeny:** za správne rozhodnutia hviezdičky (tri za misiu bez chyby)
  a odznaky „Bez jedinej chyby“ a „Majster internetu“ (všetky misie na tri
  hviezdičky); za objavené pasce teplomer, bonusová hra a odznak „Zberateľ
  pascí“ (všetky pasce).
- **Začať odznova** zatvorí okienka (hviezdičky), odznaky a zbierka ostávajú.
  Splnené okienko sa dá kedykoľvek hrať znova aj bez toho. Úplné vymazanie
  je v režime pre vývojárov.
- **Okno po chybe:** pri kliknutí na „Vrátiť čas“ skôr než po 2,5 sekunde sa
  tlačidlo v polovici prípadov zmení na „Áno, čítal som a chápem“.

## 🔗 Prepojenie s Pravopisným trénerom

Domovská obrazovka obsahuje tri tajné tipy na skryté trofeje Pravopisného
trénera. **Pozor, spoiler pre deti:**

| Tip | Odomkne sa za | Trofej v Pravopisnom tréneri |
|-----|---------------|------------------------------|
| Sovia reč | zbierka pascí na 60 % | 25 klepnutí na sovu na domovskej obrazovke |
| Ypsilonový špekulant | odznak Majster internetu | výber kategórií, kde je každá odpoveď y; odomkne aj Nočný zošit |
| Íčkový špekulant | odznak Zberateľ pascí | výber kategórií, kde je každá odpoveď mäkké i |

Prepojenie je len textové: hry si nevymieňajú žiadne dáta a Internetový
tréner nezisťuje, či dieťa trofej naozaj získalo. Tipy vychádzajú zo
správania Pravopisného trénera v4.0 až v6.0; pri zmene jeho trofejí treba
texty v poli `TIPS` upraviť. V režime pre vývojárov sú všetky tipy viditeľné.

## 👪 Panel „Pre rodičov a učiteľov“: pracovná verzia

Panel na domovskej obrazovke (postup vypočuť, uchovať dôkazy, škola, polícia)
je **draft**. Informácie v ňom nie sú overené ani finálne, neprešli odbornou
ani právnou kontrolou a autori nenesú žiadnu zodpovednosť za ich správnosť,
úplnosť ani aktuálnosť. Rovnaké upozornenie je priamo v paneli aj pri odkaze
naň.

## 🛠️ Režim pre vývojárov

V pätičke domovskej obrazovky je číslo verzie. Sedem rýchlych kliknutí naň
(od štvrtého sa pri čísle zobrazuje odpočet) zapne režim pre vývojárov: všetky okienka sú odomknuté v ľubovoľnom poradí
a pribudnú tlačidlá „Vymazať postup“ a „Vypnúť režim“. Režim je určený pre
rodičov, učiteľov a testovanie.

## ➕ Pridanie novej misie

Misie sú dáta v poli `MISSIONS`, stránky v objekte `PAGES`. Typy krokov:

- `goto`: zobrazí stránku z `PAGES` (`page`, `url`, `tab`).
- `click`: čaká na klik na `target`; voliteľný `trap` je pasca.
- `decision`: rozhodnutie; `place: "chrome"` je výzva pri adresnom riadku,
  `place: "page"` je prekrytie v obsahu stránky (voliteľný `head` nahradí
  nadpis výzvy prehliadača). Možnosti v `opts`
  (`good: true/false`, `note`, prípadne `info` pre neutrálnu možnosť).
- `save`: pravý klik na `target`, menu, dialóg uloženia.
- `custom`: vlastná minihra; funkcia `run(done)` vykreslí obsah a po
  skončení zavolá `done()`. Časovač ukladá do `cur.timer`, aby sa pri
  odchode z misie zrušil.

Spoločné polia: `task` (zadanie), `ask` (rada po kliknutí na „Spýtam sa
dospelého“), `lesson` (vysvetlenie po chybe), `anim` (`fly` s `labels`,
`popups` s voliteľnými `words`, `mask`, `hook`; `who` pomenuje cieľovú
postavu vo `fly`). Zlá možnosť v `opts` môže mať vlastné `lesson`, `anim`,
`labels` a `words`. Misia môže mať `outro` (text na záverečnej obrazovke). Krok môže mať
`hint` (text pre žiarovku). Animácia `mask` berie popis masky z `labels[0]`
a skutočnú postavu z `who`. Krok `click` môže mať
funkciu `after`, ktorá po správnom kliku upraví stránku. Šípka Späť
v nakreslenom prehliadači má selektor `[data-k=back]`.

## 🧪 Testy

- `python3 tests/playthrough.py` prejde všetkých 14 misií z `file://` a zlyhá pri chybe skriptu alebo pri sieťovej požiadavke stránky. Vyžaduje balík Playwright a Chromium.
- `python3 tests/hygiena.py` skontroluje súbory a commity; nič neinštaluje.

Podrobnosti sú v [`tests/README.md`](tests/README.md).

## ⚠️ Známe obmedzenia

- Panel „Pre rodičov a učiteľov“ je draft bez odbornej a právnej kontroly.
- Hra je testovaná v Chrome. Safari, Firefox, Edge a Brave vrátane ukladania postupu testované nie sú.
- Určené pre počítač s myšou; verzia pre tablet a mobil neexistuje.
- Veľká misia (posledné okienko) sa pripravuje.
- Tipy do Pravopisného trénera vychádzajú z jeho verzií 4 až 6 a proti aktuálnej verzii overené nie sú.

## 🧹 Hygiena

Repozitár neobsahuje osobné údaje, heslá, tokeny, adresy ani iné identifikátory. Mená v hre sú vymyslené, domény používajú rezervovanú koncovku `.example` a heslá v hre sú ukážkové. Pred každým commitom a pull requestom sa spúšťa `tests/hygiena.py`; pravidlá sú v `CLAUDE.md`.

## 🚢 Vydanie

Odkazy na vytvorenie vydania so značkou, na pull requesty a na nastavenia repozitára sú v [`docs/VYDANIE.md`](docs/VYDANIE.md).

## 🏷️ Verzia

Hra v8.0, `tests/playthrough.py` v1.0, `tests/hygiena.py` v1.0, README v2, 2026-12-10. História verzií skriptov je na začiatku každého súboru s kódom. README v2 prevzalo spoločný formát repozitárov (hlavička s odznakmi, sekcie Súbory, Hygiena, Verzia, Licencia).

| Verzia | Dátum | Zmeny |
|--------|------------|-------|
| v8.0 | 2026-12-09 | Vyskakovacie okná majú čistý papier bez linajok (linajky sa neprekrývajú s textom). |
| v7.0 | 2026-12-09 | Tajné tipy do Pravopisného trénera ako odmena (Sovia reč, Ypsilonový a Íčkový špekulant). |
| v6.0 | 2026-12-09 | Oprava prekrývania čísla verzie oznamom; misia „Hra alebo reklama?“ s hrateľnou minihrou prerušenou reklamou; odznaky „Majster internetu“ a „Zberateľ pascí“; krok typu `custom`. |
| v5.0 | 2026-12-09 | Misie „Múdry robot“, „Hra alebo reklama?“, „Moja adresa“; žiarovka s nápoveďou; zbierka pascí s teplomerom a bonusová hra „Lovec pascí“; tlačidlo „Začať odznova“; občasná zámena tlačidla po chybe; mriežka okienok podľa počtu misií. |
| v4.0 | 2026-12-09 | Misie „Videohovor“, „Podozrivý súbor“, „Nákupy v hre“; číslo verzie v pätičke a režim pre vývojárov; panel pre rodičov označený ako pracovná verzia; číslo verzie v názve súboru. |
| v3.0 | 2026-12-09 | Domov ako 12 okienok otváraných postupne; misie „Dobré heslo“, „Školský účet“, „Zmazať sa nedá?“, „Keď to nie je sranda“; striedanie mien; poučenie a animácia pre každú zlú možnosť; panel pre rodičov a učiteľov. |
| v2.0 | 2026-12-09 | Nové misie „Úlohy zo školy“ a „Nový kamarát“, klikateľná šípka Späť, animácia `mask`, vlastné texty pre `popups`, krok `click` s funkciou `after`. |
| v1.0 | 2026-12-09 | Prvé vydanie: nakreslený prehliadač, engine misií, 2 krátke misie, zamknutá dlhá misia, hviezdičky, odznaky. |

## 📄 Licencia

MIT, pozri [`LICENSE`](LICENSE).
