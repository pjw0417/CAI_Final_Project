"""Dependency-free SVG charts for controlled MINT reports."""
from html import escape
from pathlib import Path

CONDITIONS = ("75_25", "50_50", "25_75", "generic_50_50", "single_full")
LABELS = {"75_25": "75/25 informative", "50_50": "50/50 informative", "25_75": "25/75 informative", "generic_50_50": "50/50 generic", "single_full": "Single full"}
COLORS = {"75_25": "#3478a8", "50_50": "#298565", "25_75": "#7862a8", "generic_50_50": "#d08a32", "single_full": "#596579"}


def write_bars(path: Path, title: str, rows):
    """rows: (condition, correct, completed). Missing conditions are omitted."""
    rows = [r for r in rows if r[2] > 0]
    width, height = 800, max(240, 96 + 55 * len(rows))
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title, quote=True)}">',
             '<rect width="100%" height="100%" fill="white"/>',
             f'<text x="24" y="32" font-family="Arial,sans-serif" font-size="20" font-weight="bold">{escape(title)}</text>']
    for i, (condition, correct, total) in enumerate(rows):
        y = 69 + i * 55
        fraction = correct / total
        parts += [f'<text x="24" y="{y+17}" font-family="Arial,sans-serif" font-size="14">{escape(LABELS[condition])}</text>',
                  f'<rect x="220" y="{y}" width="420" height="25" fill="#eef1f4"/>',
                  f'<rect x="220" y="{y}" width="{420*fraction:.1f}" height="25" fill="{COLORS[condition]}"/>',
                  f'<text x="655" y="{y+18}" font-family="Arial,sans-serif" font-size="14">{fraction:.1%} ({correct}/{total})</text>']
    parts.append('</svg>')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('\n'.join(parts) + '\n')


def write_heatmap(path: Path, rows):
    """rows: (task_set, condition, correct, completed)."""
    sets = list(dict.fromkeys(row[0] for row in rows))
    width, height = 870, 110 + 46 * len(sets)
    lookup = {(task_set, condition): (correct, total) for task_set, condition, correct, total in rows}
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="MINT accuracy by task set and condition">',
             '<rect width="100%" height="100%" fill="white"/>',
             '<text x="24" y="32" font-family="Arial,sans-serif" font-size="20" font-weight="bold">MINT accuracy by task set and condition</text>']
    for j, condition in enumerate(CONDITIONS):
        parts.append(f'<text x="{165+j*140}" y="75" font-family="Arial,sans-serif" font-size="12">{escape(LABELS[condition])}</text>')
    for i, task_set in enumerate(sets):
        y = 91 + 46*i
        parts.append(f'<text x="24" y="{y+27}" font-family="Arial,sans-serif" font-size="14">{escape(task_set)}</text>')
        for j, condition in enumerate(CONDITIONS):
            x = 162 + j*140
            pair = lookup.get((task_set, condition))
            if pair:
                correct, total = pair
                fraction = correct / total
                color = f'rgb({int(240-150*fraction)},{int(245-60*fraction)},{int(245-110*fraction)})'
                label = f'{fraction:.1%} ({correct}/{total})'
            else:
                color, label = '#f0f0f0', 'pending'
            parts += [f'<rect x="{x}" y="{y}" width="132" height="36" fill="{color}"/>',
                      f'<text x="{x+6}" y="{y+23}" font-family="Arial,sans-serif" font-size="12">{label}</text>']
    parts.append('</svg>')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('\n'.join(parts) + '\n')
