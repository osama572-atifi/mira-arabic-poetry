#!/usr/bin/env python3
import sys, pathlib
root=pathlib.Path(__file__).resolve().parents[1]
if len(sys.argv)!=2:
 print("Usage: python scripts/configure_site.py https://USERNAME.github.io/mira-arabic-poetry/");sys.exit(2)
base=sys.argv[1].strip()
if not base.startswith('https://') or not base.endswith('/'):
 print('Base URL must begin with https:// and end with /.');sys.exit(2)
old='https://YOUR-GITHUB-USERNAME.github.io/mira-arabic-poetry/'
for p in root.rglob('*'):
 if p.is_file() and p.suffix.lower() in {'.html','.xml','.txt','.json'}:
  try:s=p.read_text(encoding='utf-8')
  except:continue
  if old in s:p.write_text(s.replace(old,base),encoding='utf-8')
print('Updated site base URL to:',base)
