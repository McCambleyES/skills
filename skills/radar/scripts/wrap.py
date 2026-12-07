#!/usr/bin/env python3
"""Write Radar's page as one complete HTML document, ready to publish.

Usage: python3 wrap.py <out.html>

page.html is a fragment: it starts at <title> and has no doctype, <html>, <head>
or <body>. The publish tools need a whole document, so this puts page.html in the
same shell the live page has always had. The shell's viewport-fit=cover and its
safe-area padding are what the page's .brandrule and .band rules allow for.

It also fills page.html's placeholders (__JIRA_BROWSE_URL__, __TICKET_KEY_PREFIX__)
from the private config at ~/.claude/radar-config.md (`key: value` lines).
"""
import pathlib
import sys

RADAR = pathlib.Path(__file__).resolve().parent.parent
HEAD = (
    '<!doctype html><html><head><meta charset=utf8>'
    '<meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover">'
    '<style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);'
    'padding-bottom:env(safe-area-inset-bottom,0px)}html{scroll-padding-top:env(safe-area-inset-top,0px)}'
    'body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}'
    'img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style></head><body>\n'
)

CONFIG = pathlib.Path.home() / ".claude" / "radar-config.md"
PLACEHOLDERS = {"__JIRA_BROWSE_URL__": "jira_browse_url", "__TICKET_KEY_PREFIX__": "ticket_key_prefix"}


def config():
    if not CONFIG.exists():
        sys.exit(f"missing {CONFIG}: see the radar skill's README entry for its keys")
    pairs = (ln.split(":", 1) for ln in CONFIG.read_text().splitlines() if ":" in ln and not ln.startswith(("#", " ")))
    return {k.strip(): v.strip() for k, v in pairs}


if len(sys.argv) != 2:
    sys.exit(__doc__)
cfg = config()
page = (RADAR / "page.html").read_text()
for mark, key in PLACEHOLDERS.items():
    if not cfg.get(key):
        sys.exit(f"{CONFIG} has no {key}")
    page = page.replace(mark, cfg[key])
out = pathlib.Path(sys.argv[1])
out.write_text(HEAD + page + "\n</body></html>")
print(f"wrote {out} ({out.stat().st_size} bytes)")
