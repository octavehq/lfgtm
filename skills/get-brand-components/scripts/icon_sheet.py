#!/usr/bin/env python3
"""icon_sheet.py: draw a kit's icons.json as a numbered contact sheet, so each icon can be named for what it shows.

  icon_sheet.py <kit-dir-or-icons.json> --out <sheet.html|sheet.png>

Every entry is drawn at 56px over its index and current name; an entry whose markup is not valid SVG is
listed as BROKEN and not drawn. Read the sheet, then rewrite icons.json: name each icon for what it shows
(bar-chart, calendar, arrow-up-right), and remove broken entries, rating stars, social and third-party
logos, spinners and anything that is not an icon the brand uses to illustrate a point. A .png needs
Playwright; without it pass an .html path and open it.
"""
import argparse
import html
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from kit_validation import PLACEHOLDER_ICON_NAME, svg_root


def entries(path):
    icons = json.loads(path.read_text())
    return icons if isinstance(icons, list) else [{'name': k, **v} for k, v in icons.items() if isinstance(v, dict)]


def sheet(icons):
    """The contact sheet as HTML, and the entries that could not be drawn."""
    cells, broken = [], []
    for i, entry in enumerate(icons):
        name = str(entry.get('name') or '')
        view = str(entry.get('viewBox') or '0 0 24 24')
        inner = str(entry.get('inner') or '')
        try:
            svg_root(f'<svg viewBox="{view}">{inner}</svg>')
        except (ValueError, ET.ParseError):
            broken.append(name or str(i))
            art = '<div class="bad">BROKEN</div>'
        else:
            art = f'<svg viewBox="{html.escape(view)}" width="56" height="56" fill="none" stroke="currentColor" stroke-width="1.5">{inner}</svg>'
        flag = ' class="todo"' if PLACEHOLDER_ICON_NAME.search(name) else ''
        cells.append(f'<figure>{art}<figcaption{flag}>{i}: {html.escape(name) or "(no name)"}</figcaption></figure>')
    page = ('<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Icon sheet</title>'
            '<style>body{font:12px ui-monospace,monospace;color:#111;background:#fff;margin:24px;display:flex;flex-wrap:wrap;gap:20px}'
            'figure{width:132px;margin:0;text-align:center}figcaption{margin-top:8px;word-break:break-all}'
            '.todo{color:#b42318}.bad{height:56px;line-height:56px;color:#b42318}</style>'
            + ''.join(cells) + '</html>')
    return page, broken


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('source', type=Path, help='a kit directory, or an icons.json file')
    ap.add_argument('--out', type=Path, required=True, help='.html writes the sheet; .png also renders it (needs Playwright)')
    args = ap.parse_args()
    path = args.source / 'icons.json' if args.source.is_dir() else args.source
    if not path.is_file():
        raise ValueError(f'no icons.json at {path}')
    if args.out.suffix.lower() not in ('.html', '.png'):
        raise ValueError('--out must end in .html or .png')
    icons = entries(path)
    page, broken = sheet(icons)
    page_path = args.out.with_suffix('.html')
    page_path.parent.mkdir(parents=True, exist_ok=True)
    page_path.write_text(page)
    print(f'{len(icons)} icons, {len(broken)} broken' + (': ' + ', '.join(broken) if broken else ''))
    print(page_path)
    if args.out.suffix.lower() == '.png':
        import importlib.util
        import subprocess
        if not importlib.util.find_spec('playwright'):
            raise RuntimeError(f'rendering {args.out.name} needs Playwright; the sheet is at {page_path}')
        render_py = Path(__file__).resolve().parent / 'render.py'
        r = subprocess.run([sys.executable, str(render_py), '--file', str(page_path), '--out', str(args.out), '--width', '1000', '--height', '400', '--scale', '1'],
                           capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError('render failed: ' + (r.stderr or r.stdout)[-400:])
        print(args.out)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, RuntimeError) as error:
        sys.exit('ERROR: ' + str(error))
