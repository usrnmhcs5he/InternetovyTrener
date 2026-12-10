#!/usr/bin/env python3
"""
Internetový tréner: automatický prechod hrou (Playwright)

História verzií
v1.0 (2026-12-09)
  - Prvé vydanie: prechod všetkými 14 misiami z lokálneho súboru
    (file://) vrátane zlých odpovedí, žiarovky, zbierky pascí,
    bonusovej hry, režimu pre vývojárov a tlačidla Začať odznova.
  - Kontroluje chyby skriptu a to, že stránka neurobí žiadnu
    sieťovú požiadavku.

Použitie:
  python3 tests/playthrough.py [cesta/k/internetovy-trener-vX.html]
Bez argumentu sa použije najvyššia verzia v koreni repozitára.
Premenná CHROME_PATH voliteľne určí cestu k Chrome/Chromium.
"""
import glob, os, re, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def latest():
    files = glob.glob(os.path.join(ROOT, "internetovy-trener-v*.html"))
    if not files:
        sys.exit("Nenašiel som internetovy-trener-v*.html v koreni repozitára.")
    return max(files, key=lambda f: int(re.search(r"-v(\d+)\.html$", f).group(1)))

def main():
    path = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else latest()
    print("Testujem:", os.path.basename(path))
    with sync_playwright() as pw:
        kw = {"args": ["--no-sandbox"]}
        if os.environ.get("CHROME_PATH"):
            kw["executable_path"] = os.environ["CHROME_PATH"]
        b = pw.chromium.launch(**kw)
        pg = b.new_page(viewport={"width": 1100, "height": 1150})
        errs, reqs = [], []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("request", lambda r: reqs.append(r.url))
        pg.clock.install()  # časovače (žiarovka, reklama) riadi test
        pg.goto("file://" + path)
        c = pg.click

        def rw():
            c("#rewind")
            if pg.locator("#rewind2").count():  # forík "Áno, čítal som"
                c("#rewind2")

        def fin(tag):
            t = pg.inner_text("#modalBox")
            assert "Misia splnená" in t, (tag, t)
            print("  ok", tag)
            c("#toHome")

        def ov(i): c(".ov [data-o='%d']" % i)
        def pm(i): c(".perm [data-o='%d']" % i)
        def wrong(sel, force=False):
            pg.click(sel, force=force)
            rw()

        # 1. misia vrátane žiarovky a všetkých pascí
        c("[data-m=obrazok]")
        c("#bulb")
        assert "nabíja" in pg.inner_text("#toast")
        pg.clock.run_for(21000)
        assert pg.get_attribute("#bulb", "class") == "ready"
        pg.click("#bulb", force=True)
        assert pg.inner_text("#owlSay").startswith("💡")
        wrong("[data-k=adres]"); wrong("[data-k=adres]")
        c("[data-k=zviera] >> nth=0")
        wrong(".perm [data-o='0']"); pm(1)
        wrong(".ov [data-o='0']"); ov(1)
        pg.locator("#foxImg").scroll_into_view_if_needed()
        wrong("[data-k=dlad]", force=True)
        pg.locator("#foxImg").scroll_into_view_if_needed()
        c("#foxImg", button="right"); c("[data-c=save]"); c("[data-d=yes]")
        fin("obrazok")
        assert "4 z" in pg.inner_text("#thermo b"), pg.inner_text("#thermo b")

        # postupné odomykanie: ďalšie okienko je práve jedno
        assert pg.locator("[data-m=skola]").count() == 0

        # režim pre vývojárov (7 klikov na verziu)
        for _ in range(5): c("#btnVer")
        assert "ešte 2×" in pg.inner_text("#btnVer")
        for _ in range(2): c("#btnVer")
        assert pg.locator("#devOff").count() == 1

        c("[data-m=pocasie]"); pm(1); c("[data-k=den] >> nth=1"); pm(1); ov(1); c("[data-k=mam]"); fin("pocasie")
        c("[data-m=skola]"); c("[data-k=lnk]"); wrong("[data-k=login]"); c("[data-k=back]"); c("[data-k=real]"); c("[data-k=login]"); fin("skola")
        c("[data-m=kamarat]"); c("[data-k=odp] >> nth=0"); wrong(".ov [data-o='0']"); ov(1); ov(1); ov(2); fin("kamarat")
        c("[data-m=heslo]"); wrong(".ov [data-o='1']"); ov(2); ov(1); wrong(".perm [data-o='0']"); pm(1); fin("heslo")
        c("[data-m=ucty]"); ov(1); ov(1); ov(1); ov(1); fin("ucty")
        c("[data-m=zmazat]"); c("[data-k=del]"); ov(1); ov(1); ov(1); fin("zmazat")
        c("[data-m=sikana]"); wrong(".ov [data-o='1']"); ov(2); ov(1); ov(1); ov(2); fin("sikana")
        c("[data-m=kamera]"); pm(0); c("[data-k=call]"); pm(1); ov(1); fin("kamera")
        c("[data-m=subor]"); wrong("[data-k=exe]", force=True); c("[data-k=mp3]"); ov(2); pm(1); fin("subor")
        c("[data-m=nakupy]"); c("[data-k=play]"); ov(2); ov(1); ov(1); fin("nakupy")
        c("[data-m=ai]"); c("[data-k=q]"); wrong(".ov [data-o='0']"); ov(1); ov(1); ov(1); fin("ai")
        c("[data-m=pozornost]")
        for _ in range(3): c("[data-k=jump]")
        pg.clock.run_for(6000)  # odpočet reklamy
        wrong(".ov [data-o='0']"); ov(2); ov(1); ov(1); fin("pozornost")
        c("[data-m=email]"); wrong(".ov [data-o='1']"); ov(2); ov(1); fin("email")

        # tipy do Pravopisného trénera (v režime pre vývojárov všetky)
        assert pg.locator(".tip:not(.off)").count() == 3

        # bonusová hra
        c("#btnHunt")
        for _ in range(10):
            c("#hTrap"); c("#hNext")
        assert "Lovec pascí:" in pg.inner_text("#modalBox")
        c("#hEnd")

        # panel pre rodičov je označený ako draft
        c("#btnInfo")
        assert "PRACOVNÁ VERZIA" in pg.inner_text("#modalBox")
        c("#closeInfo")

        # Začať odznova: okienka sa zatvoria, zbierka ostáva
        c("#devOff"); c("#btnAgain"); c("#yesAgain")
        assert pg.locator("[data-m]").count() == 1
        assert not pg.inner_text("#thermo b").startswith("🌡 Zbierka pascí: 0 ")

        net = [u for u in reqs if not u.startswith("file:")]
        b.close()
    print("Chyby skriptu:", errs)
    print("Sieťové požiadavky stránky:", net)
    if errs or net:
        sys.exit(1)
    print("VŠETKO V PORIADKU")

if __name__ == "__main__":
    main()

# v1.0 (2026-12-09) koniec súboru
