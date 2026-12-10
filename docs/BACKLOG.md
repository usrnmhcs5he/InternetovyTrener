# Backlog

## Najbližšie

- **Testovanie s deťmi a dospelými.** Sledovať: kde sa dieťa zasekne
  (pravý klik, šípka Späť), či číta vysvetlenie po chybe, či samo použije
  "Spýtam sa dospelého", ktoré misie sú pridlhé, či nezačne automaticky
  klikať Blokovať a malé tlačidlá. Voliteľne pripraviť pozorovací hárok.
- **Kontrola panela pre rodičov** odborníkom a právnikom; potom odstrániť
  označenie draftu.
- **Overiť tipy do Pravopisného trénera** proti jeho aktuálnej verzii;
  zvážiť prepis tipov na hádanky.
- **Test v Safari, Firefoxe, Edge, Brave** vrátane ukladania postupu.
- **Licencia repozitára.**

## Obsah

- Veľká misia (posledné okienko): dlhší príbeh alebo arkáda; možná odmena
  za všetky misie alebo všetky pasce.
- Jedno voľné okienko v mriežke.
- Nápady na misie: posielanie vlastných fotiek neznámym, internetové výzvy
  a reťazové správy, falošné fotky a videá, modul pre tablet a mobil
  (nakreslený telefón, prístup k fotkám), samostatné minihry pre chaty.
- Viac prípadov, kde je povolenie správne, ak testovanie ukáže reflex
  "vždy blokuj".

## Technika

- Prepojenie s Pravopisným trénerom v opačnom smere alebo cez kódy
  (vyžaduje úpravu Pravopisného trénera).
- Webové nasadenie podľa vzoru Pravopisného trénera: build bez inline
  kódu, prísna CSP v hlavičkách, PWA. Jednosúborová offline verzia ostáva.
- Zvážiť CSP s hashmi namiesto `'unsafe-inline'` (pri builde).
- Rozhodnúť, či verziu v názve súboru v repozitári ponechať, alebo ju
  nahradiť tagmi a verzovaný názov generovať až pri vydaní.
