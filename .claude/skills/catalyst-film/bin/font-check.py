#!/usr/bin/env python3
"""Font licence gate for a film (WORKING-RULES §6b). Stdlib only.

    python3 .claude/skills/catalyst-film/bin/font-check.py outputs/<film>

Scans the film's code (video/src/**/*.ts,tsx) and every page it captures or builds (build/**/*.html, *.css, *.mjs)
for font stacks. A stack passes only when its FIRST family is a licensed font that the same project actually loads
(@font-face, FontFace, or a Google Fonts / Zoho CDN link). A stack that starts with, or is only, a system or
generic family (SF, -apple-system, system-ui, Menlo, Monaco, Helvetica, Arial, Georgia, Times, Segoe, Consolas,
ui-monospace, plain monospace/sans-serif/serif) fails: it renders in an OS font that is not licensed for our videos.
Fallbacks AFTER a loaded licensed first family are allowed (they never render). "Loaded" is checked per unit:
video/src as one, and each top-level folder under build/ (a page with its own css) on its own.

Exit 1 on any failure. Text in screenshots counts too: run it before every capture round and before any render.
"""
import re
import sys
from pathlib import Path

# Fonts we may use. Zoho Puvi: Zoho's own typeface. The rest: SIL Open Font License (free for commercial video).
LICENSED = {
    "zohopuvi", "zoho puvi", "inter", "jetbrainsmono", "jetbrains mono", "source serif 4", "sourceserif4",
    "source sans 3", "ibm plex mono", "ibm plex sans", "noto sans", "noto serif", "lora", "roboto mono",
}
# System / OS fonts: never as the first (rendered) family.
SYSTEM = re.compile(
    r"^(sf ?(pro|mono|compact)?.*|\.sf ns.*|san francisco|-apple-system|blinkmacsystemfont|system-ui|ui-(monospace|sans-serif|serif|rounded)"
    r"|menlo|monaco|helvetica( neue)?|arial|georgia|times( new roman)?|courier( new)?|segoe ui|consolas|verdana|tahoma"
    r"|trebuchet ms|avenir.*|futura|gill sans|calibri|cambria|lucida.*|apple.*|pingfang.*|hiragino.*"
    r"|monospace|sans-serif|serif|cursive|fantasy)$", re.I)
GENERIC_OK = {"inherit", "initial", "unset", "revert"}

STACK_CSS = re.compile(r"font-family\s*:\s*([^;}\"'\n][^;}\n]*|\"[^;}\n]*|'[^;}\n]*)", re.I)
STACK_JS = re.compile(r"(?:fontFamily\s*:\s*|const\s+\w*(?:FONT|MONO|UI|Font|Mono)\w*\s*=\s*)([\"'`])(.+?)\1")
LOADS = re.compile(r"(?:@font-face\s*\{[^}]*font-family\s*:\s*[\"']?([^;\"'}]+)|new\s+FontFace\(\s*[\"'`]([^\"'`]+)|family=([A-Za-z0-9+]+))", re.I)
ZOHO_INTER = re.compile(r"zohocdn\.com/webfonts/inter", re.I)


def fam(name: str) -> str:
    return name.strip().strip("\"'` ").lower()


def first_family(stack: str) -> str:
    stack = re.sub(r"\$\{[^}]*\}", "", stack).replace("!important", "")
    parts = [fam(p) for p in stack.split(",") if fam(p)]
    return parts[0] if parts else ""


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    film = Path(sys.argv[1]).resolve()
    files = [p for p in (film / "video/src").rglob("*") if p.suffix in (".ts", ".tsx")]
    files += [p for p in (film / "build").rglob("*") if p.suffix in (".html", ".css", ".mjs") and "node_modules" not in p.parts]
    def unit(p: Path) -> str:
        r = p.relative_to(film).parts
        return "/".join(r[:2]) if r[0] == "build" else "video/src"
    loaded: dict[str, set] = {}
    for p in files:
        t = p.read_text(errors="ignore")
        u = loaded.setdefault(unit(p), set())
        # @font-face aliases of a licensed font (Zoho's CDN serves Inter as InterReg/InterLight/…, Zoho Puvi as Zoho Puvi)
        for blk in re.findall(r"@font-face\s*\{[^}]*\}", t, re.I):
            fm = re.search(r"font-family\s*:\s*[\"']?([^;\"'}]+)", blk, re.I)
            if fm and re.search(r"zohocdn\.com/(webfonts/inter|zohofonts/zohopuvi)|fonts\.gstatic\.com/s/(inter|jetbrainsmono|sourceserif4)", blk, re.I):
                LICENSED.add(fam(fm.group(1)))
        for m in LOADS.finditer(t):
            u.add(fam((m.group(1) or m.group(2) or (m.group(3) or "").replace("+", " "))))
        if ZOHO_INTER.search(t):
            u.add("inter")
    fails, seen = [], set()
    for p in files:
        t = p.read_text(errors="ignore")
        rel = p.relative_to(film)
        stacks = [m.group(1) for m in STACK_CSS.finditer(t)] + [m.group(2) for m in STACK_JS.finditer(t)]
        for st in stacks:
            f0 = first_family(st)
            if not f0 or f0 in GENERIC_OK:
                continue
            key = (str(rel), f0)
            if key in seen:
                continue
            seen.add(key)
            if SYSTEM.match(f0):
                fails.append(f"✗ {rel}: renders in a system font ({f0!r}) — stack: {st.strip()[:90]}")
            elif f0 not in LICENSED:
                fails.append(f"✗ {rel}: {f0!r} is not on the licensed list (add it only after checking its licence)")
            elif f0 not in loaded.get(unit(p), set()):
                fails.append(f"✗ {rel}: {f0!r} is licensed but never loaded here (@font-face / FontFace / font link) — it would fall back to a system font")
    for line in fails:
        print(line)
    print(("✗ fonts: %d problem(s)" % len(fails)) if fails else "✓ fonts: every stack starts with a licensed, loaded font")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
