#!/usr/bin/env python3
"""Sync the companion fragment into the root app and standalone preview.

Run before tools/make-beta.py after editing companions-fragment.html.
The fragment is intentionally inline so the app keeps working offline and
Capacitor's existing sync script needs no additional asset-copy rules.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
fragment = (ROOT / 'tools/companions-fragment.html').read_text(encoding='utf-8').strip()
marker = '<!-- Taiwan companions:'
for relative, closing in [('index.html', '</body>'), ('prototype/companions.html', '<script>let demoTimer;')]:
    path = ROOT / relative
    html = path.read_text(encoding='utf-8')
    if html.count(marker) != 1:
        raise ValueError(f'{relative}: expected exactly one companion fragment')
    start = html.index(marker)
    end = html.index(closing, start)
    path.write_text(html[:start] + fragment + '\n' + html[end:], encoding='utf-8')
    print('Synced', relative)
