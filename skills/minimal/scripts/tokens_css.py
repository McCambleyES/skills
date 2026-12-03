#!/usr/bin/env python3
"""Regenerate tokens.css from tokens.json, and check contrast.

Usage: python3 tokens_css.py [--check]

Writes ../tokens.css: every token as a CSS custom property. Light values sit on
:root; dark values apply under prefers-color-scheme (unless data-theme="light")
and under [data-theme="dark"]. Type styles become --t-<style>-size, -lh, -weight
and -track; font families become --font-<family>. Any family other than color
and type whose token values are {light, dark} objects is themed the same way.

--check prints the WCAG contrast of the text pairs the usage notes promise, in
both themes, and exits 1 if one falls below its floor.
"""
import json
import pathlib
import re
import sys

SKILL = pathlib.Path(__file__).resolve().parent.parent


def css_value(v):
    m = re.fullmatch(r"\{([A-Za-z0-9_.-]+)\}", str(v))
    return f"var(--{m.group(1)})" if m else str(v)


def split(v, first):
    if isinstance(v, dict):
        return v.get("light", v.get(first)), v.get("dark", v.get(first))
    return v, v


def build(tokens):
    first = tokens["color"]["themes"][0]["id"]
    light, dark, common = [], [], []
    families = [tokens["color"]] + [tokens[k] for k in tokens if k not in ("name", "version", "color", "type")]
    for fam in families:
        for t in fam.get("tokens", []):
            lv, dv = split(t["value"], first)
            if lv == dv:
                common.append(f"--{t['name']}:{css_value(lv)};")
            else:
                light.append(f"--{t['name']}:{css_value(lv)};")
                dark.append(f"--{t['name']}:{css_value(dv)};")
    for k, v in tokens["type"]["families"].items():
        common.append(f"--font-{k}:{v};")
    for g in tokens["type"]["groups"]:
        for s in g["styles"]:
            n = s["name"]
            common.append(f"--t-{n}-size:{s['fontSize']}; --t-{n}-lh:{s['lineHeight']}; "
                          f"--t-{n}-weight:{s['fontWeight']}; --t-{n}-track:{s.get('letterSpacing', 'normal')};")
    return "\n".join([
        f"/* Generated from {tokens.get('name', 'Minimal')} tokens.json by minimal/scripts/tokens_css.py. Do not edit by hand. */",
        ":root{color-scheme:light;", *("  " + x for x in common + light), "}",
        '@media (prefers-color-scheme: dark){ :root:not([data-theme="light"]){color-scheme:dark;',
        *("  " + x for x in dark), "}}",
        ':root[data-theme="dark"]{color-scheme:dark;', *("  " + x for x in dark), "}",
    ]) + "\n"


def lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# (text token, grounds, floor)
PAIRS = [
    ("ink", ["paper", "panel", "chip", "fill", "danger-tint", "tint-green", "tint-yellow", "tint-orange", "tint-red",
             "cat-green", "cat-grey", "cat-blue", "cat-pink", "insight", "insight-tint", "note"], 4.5),
    ("ink-2", ["paper", "panel", "chip", "fill", "danger-tint", "tint-green", "tint-yellow", "tint-orange", "tint-red",
               "cat-green", "cat-grey", "cat-blue", "cat-pink", "insight", "insight-tint", "note"], 4.5),
    ("ink-3", ["paper", "panel"], 4.5),
    ("danger", ["paper", "danger-tint"], 4.5),
    ("on-ink", ["ink"], 4.5),
    ("on-bar", ["bar", "footer", "urgent"], 4.5),
    ("on-brand", ["brand"], 4.5),
    ("decision", ["paper"], 3.0),
    ("brand", ["paper"], 3.0),
    ("marker", ["paper"], 3.0),
]


def check(tokens):
    vals = {}
    for t in tokens["color"]["tokens"]:
        vals[t["name"]] = split(t["value"], "light")
    ok = True
    for theme, i in (("light", 0), ("dark", 1)):
        for fg, grounds, floor in PAIRS:
            rs = [(g, ratio(vals[fg][i], vals[g][i])) for g in grounds]
            low = min(rs, key=lambda x: x[1])
            flag = "" if low[1] >= floor else "  << below floor"
            ok &= low[1] >= floor
            print(f"{theme:5} {fg:9} min {low[1]:5.2f} on {low[0]:12} (floor {floor}){flag}")
    return ok


if __name__ == "__main__":
    tokens = json.loads((SKILL / "tokens.json").read_text())
    if "--check" in sys.argv:
        sys.exit(0 if check(tokens) else 1)
    out = SKILL / "tokens.css"
    out.write_text(build(tokens))
    print(f"wrote {out}")
