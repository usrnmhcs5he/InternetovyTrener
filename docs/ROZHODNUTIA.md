# Rozhodnutia a ich dôvody

Záznam toho, čo sa pri návrhu rozhodlo a prečo. Pred zmenou niektorého
z týchto bodov si prečítať dôvod.

## Forma

| Rozhodnutie | Dôvod |
|---|---|
| Nakreslený prehliadač (rám, adresný riadok), výzvy o povolenie pri adresnom riadku | Skutočné výzvy kreslí prehliadač mimo stránky. Dialóg v obsahu stránky by deti naučil zlý vizuálny model. |
| Aj prípady, kde je povolenie správne (počasie a poloha, videohovor a kamera) | Samé pasce učia "vždy odmietni", nie úsudok. |
| Po chybe animácia následku a "Vrátiť čas", žiadny trest | Cieľom je pochopenie, nie strach z chyby. |
| Tlačidlo "Spýtam sa dospelého" bez penalizácie, s odznakom | Je to hlavné pravidlo hry, má byť odmenené. |
| Zbierka pascí (teplomer) a bonusová hra za objavené zlé odpovede | Deti sa nemajú báť experimentovať. Hviezdičky platia za najlepší pokus, skúšanie ich nezhorší. |
| Bonusová hra bez časovača | Misia o pozornosti kritizuje časový tlak; odpočítavanie by jej protirečilo. |
| Žiarovka s nápoveďou po 20 s (po chybe po 3 s) | Dieťa, ktoré sa zasekne, od hry odíde. |
| Občasná zámena tlačidla "Vrátiť čas" pri rýchlom kliku | Jemne núti prečítať si vysvetlenie. |
| Okienka bez čísel a bez dátumov, otvárané postupne | Adventný kalendár viazaný na december by bol po Vianociach mŕtvy a 24 tém by znamenalo vatu. |
| Bonusová otázka po dlhej misii sa nerobí | Po prejdení misií sa ukázalo, že dĺžku netreba riadiť. |
| Vyskakovacie okná bez linajok | Rôznorodý obsah sa na linajky nedá spoľahlivo zarovnať. |

## Obsah

| Rozhodnutie | Dôvod |
|---|---|
| Chat je vymyslená aplikácia "Správy", nie WhatsApp | Cudzie značky sa nekopírujú a pravidlá platia v každom chate. |
| "Zmazať sa nedá?" netvrdí, že mazanie neexistuje | Aplikácie mazanie pre všetkých majú. Pravdivé je: niekto to už mohol vidieť, odfotiť, preposlať. |
| Kyberšikana: dieťa má jediné pravidlo (neodpovedať, uložiť dôkaz, povedať dospelému) | Rozhodovanie medzi školou a políciou patrí dospelým; je v paneli pre rodičov. |
| Misia o pozornosti netvrdí, že aplikácie skracujú pozornosť | Neoverené. Hra hovorí len to, čo je vidno: sú urobené tak, aby si platil, vracal sa a ťažko odchádzal. Hru prerušovanú reklamou treba vypnúť a dať overiť dospelému. |
| Školský účet: "správca sa k obsahu vie dostať", nie "číta ho" | Technicky to možné je; či a kedy to škola robí, určujú jej pravidlá. Licencie a funkcie sa neriešia. |
| E-mail: alias od dospelého namiesto hlavnej adresy | Zjednodušená verzia praxe s aliasmi pre školáka. |
| Prístup k fotkám sa zatiaľ nerieši | Patrí do budúceho modulu pre tablet a mobil. |
| Prepojenie s Pravopisným trénerom je len textové | Lokálne súbory a rôzne domény nezdieľajú úložisko. |

## Čo je a nie je overené

| Tvrdenie | Stav |
|---|---|
| Hra z `file://` neurobí sieťovú požiadavku, meta CSP funguje | Overené testom v headless Chrome. |
| Funkčnosť v Safari, Firefoxe, Edge, Brave | Netestované (istota, že pobeží: stredná až vysoká). |
| `localStorage` pri `file://` | V Chrome funguje; inde netestované (istota: stredná). |
| Linka detskej istoty 116 111, nonstop, bezplatne, anonymne | Podľa letáku Ministerstva vnútra SR o kyberšikanovaní. |
| § 360b Trestného zákona (nebezpečné elektronické obťažovanie) pokrýva len najzávažnejšie prípady | Podľa nálezu Ústavného súdu č. 277/2025 Z. z. (citované stanovisko NR SR). |
| Smernica o šikanovaní v školách | Staršia 36/2018 je zrejme nahradená smernicou 1/2025; znenie nebolo čítané (istota: stredná). V hre sa číslo neuvádza. |
| Správca školského Microsoft 365 si vie prideliť prístup k súborom a pošte | Podľa odpovede v komunite Microsoftu; všeobecne známe správanie. |
| Po vyhodení zo skupiny sa k starým správam nedá dostať | Neoverené pre konkrétne aplikácie (istota: stredná); v hre "spravidla". |
| Limit mazania správ vo WhatsApp (asi 2 dni a 12 hodín) | Zo správ z roku 2022, aktuálny stav neoverený; hra limit neuvádza. |
| Podmienky trofejí Pravopisného trénera v tipoch | Z verzií 4 až 6, proti aktuálnej verzii neoverené. |
| Účinok "poučenia v momente chyby" u detí | Neoverené. Plánované testovanie s deťmi a dospelými. |

## Existujúce projekty (prieskum)

Interland (Google), OVCE.sk (eSlovensko), Buď safe online (Avast, IPčko),
Phishing Academy, A Day in the Life of the Jos, systematický prehľad
kyberbezpečnostných hier pre deti (University of Kent, 2025). Hru, ktorá
by skrývala simulované výzvy prehliadača do bežných úloh, prieskum
nenašiel (tri vyhľadávania, istota: nízka až stredná). Preberajú sa len
nápady a mechaniky, nikdy grafika, texty ani kód bez licencie.
