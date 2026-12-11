#!/usr/bin/env python3
"""Fill the laytime statement card or page template with data.

Usage: python3 fill_page.py <template.html> <data.json> <out.html>

Replaces the contents of <script type="application/json" id="data"> with the
JSON in data.json (<, > and & escaped, so no value can end the script tag). For the card
(*-card.html) only the fields the card shows are kept, so the card stays small.
"""
import json, re, sys

tpl, data, out = sys.argv[1:4]
html = open(tpl, encoding="utf-8").read()
obj = json.load(open(data, encoding="utf-8"))

if tpl.endswith("-card.html"):
    for k in ("note", "sources", "footer"):
        obj.pop(k, None)
    for p in obj.get("ports", []):
        p.pop("timeline", None)
        p.pop("periods", None)
        p["calc"] = [c for c in p.get("calc", []) if re.search(r"allowed|used|^(demurrage|despatch)$", c.get("k", ""), re.I)]

payload = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
payload = payload.replace("&", "\\u0026").replace("<", "\\u003c").replace(">", "\\u003e")
pat = re.compile(r'(<script type="application/json" id="data">)(.*?)(</script>)', re.S)
if not pat.search(html):
    sys.exit("data block not found in template")
html = pat.sub(lambda m: m.group(1) + payload + m.group(3), html, count=1)
open(out, "w", encoding="utf-8").write(html)
print(out, len(html))
