#!/usr/bin/env python3
"""
Internetový tréner: kontrola hygieny pred commitom a zverejnením

História verzií
v1.0 (2026-12-10)
  - Prvé vydanie: kontrola obsahu súborov (dlhá pomlčka, e-maily mimo
    .example, IP a MAC adresy, cesty s menom používateľa, kľúče a tokeny,
    neviditeľné znaky) a metadát commitov (autor, committer, text správy).

Použitie:
  python3 tests/hygiena.py            súbory + commity, ktoré ešte nie sú v origin/main
  python3 tests/hygiena.py --all      súbory + celá história všetkých vetiev
Kód 0 znamená čistý výsledok, kód 1 nález. Skript nič nesťahuje, používa
iba štandardnú knižnicu a príkaz git. Nález treba vždy posúdiť človekom:
skript hľadá vzory, významu textu nerozumie.
"""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Adresy, ktoré sa v repozitári smú vyskytnúť (pravidlá ich menujú ako zakázané
# alebo sú to verejné technické adresy GitHubu).
EMAIL_OK = re.compile(r"(\.example|@users\.noreply\.github\.com|^noreply@github\.com|^noreply@anthropic\.com)$", re.I)
# Identita autora a committera: iba noreply adresy GitHubu.
IDENT_OK = re.compile(r"(@users\.noreply\.github\.com|^noreply@github\.com)$", re.I)

CONTENT = [
    ("dlhá pomlčka U+2014", re.compile(r"\u2014")),
    ("neviditeľný znak", re.compile(r"[\u200b\u200c\u200d\u2060\ufeff\u202a-\u202e]")),
    ("IPv4 adresa", re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])")),
    ("MAC adresa", re.compile(r"(?<![0-9A-Fa-f:])(?:[0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}(?![0-9A-Fa-f:])")),
    ("cesta s menom používateľa", re.compile(r"(?:/(?:home|Users)/|[A-Za-z]:\\Users\\)[\w.-]+")),
    ("cesta /root alebo /mnt", re.compile(r"(?<![\w.])/(?:root|mnt)/[\w.-]+")),
    ("súkromný kľúč", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_\w{20,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[\w-]{10,})")),
    ("priradenie tajomstva", re.compile(r"(?i)\b(?:password|passwd|secret|api[_-]?key|token)\b\s*[:=]\s*[\"'][^\"']{4,}[\"']")),
    ("odkaz na session", re.compile(r"claude\.ai/code/\w|\bsession_[A-Za-z0-9]{10,}")),
]
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")

MESSAGE = [
    ("pripísanie autorstva", re.compile(r"(?im)^\s*co-authored-by:")),
    ("odkaz na session", re.compile(r"(?i)claude-session:|claude\.ai/code")),
    ("pripísanie nástroju", re.compile(r"(?i)generated (?:with|by)|noreply@anthropic\.com")),
]
TOOL_NAME = re.compile(r"(?i)claude|anthropic")


def git(*args):
    return subprocess.run(["git", "-C", ROOT] + list(args), capture_output=True, text=True).stdout


def check_files(found):
    names = git("ls-files", "-z", "--cached", "--others", "--exclude-standard").split("\0")
    for name in filter(None, names):
        path = os.path.join(ROOT, name)
        if not os.path.isfile(path):
            continue
        try:
            text = open(path, encoding="utf-8").read()
        except UnicodeDecodeError:
            found.append("%s: binárny súbor alebo iné kódovanie, skontrolovať ručne" % name)
            continue
        for no, line in enumerate(text.split("\n"), 1):
            for label, rx in CONTENT:
                for m in rx.finditer(line):
                    found.append("%s:%d: %s: %r" % (name, no, label, m.group(0)))
            for m in EMAIL.finditer(line):
                if not EMAIL_OK.search(m.group(0)):
                    found.append("%s:%d: e-mail mimo .example: %r" % (name, no, m.group(0)))
    return len([n for n in names if n])


def check_commits(found, everything):
    rng = ["--all"] if everything else ["HEAD", "--not", "--remotes=origin/main"]
    out = git("log", "--format=%H%x1f%an%x1f%ae%x1f%cn%x1f%ce%x1f%B%x1e", *rng)
    count = 0
    for rec in filter(None, (r.strip("\n") for r in out.split("\x1e"))):
        h, an, ae, cn, ce, body = rec.split("\x1f", 5)
        count += 1
        for role, name, mail in (("autor", an, ae), ("committer", cn, ce)):
            if TOOL_NAME.search(name) or TOOL_NAME.search(mail):
                found.append("commit %s: %s je nástroj: %s <%s>" % (h[:10], role, name, mail))
            elif not IDENT_OK.search(mail):
                found.append("commit %s: %s nemá noreply adresu GitHubu: <%s>" % (h[:10], role, mail))
        for label, rx in MESSAGE:
            if rx.search(body):
                found.append("commit %s: správa obsahuje %s" % (h[:10], label))
    return count


def main():
    found = []
    files = check_files(found)
    commits = check_commits(found, "--all" in sys.argv[1:])
    print("Skontrolované súbory: %d, commity: %d" % (files, commits))
    if found:
        print("NÁLEZY (%d):" % len(found))
        for f in found:
            print("  " + f)
        sys.exit(1)
    print("HYGIENA V PORIADKU")


if __name__ == "__main__":
    main()

# v1.0 (2026-12-10) koniec súboru
