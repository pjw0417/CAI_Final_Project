"""Dependency-free SVG charts for controlled MINT reports."""
from html import escape
from pathlib import Path

CONDITIONS = ("75_25", "50_50", "25_75", "generic_50_50", "single_full")
LABELS = {"75_25": "75/25 informative", "50_50": "50/50 informative", "25_75": "25/75 informative", "generic_50_50": "50/50 generic", "single_full": "Single full"}
COLORS = {"75_25": "#3478a8", "50_50": "#298565", "25_75": "#7862a8", "generic_50_50": "#d08a32", "single_full": "#596579"}


def write_bars(path: Path, title: str, rows):
    """rows: (condition, correct, assigned). Missing conditions are omitted."""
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
    """rows: (task_set, condition, correct, assigned)."""
    sets = list(dict.fromkeys(row[0] for row in rows))
    width, height = 870, 110 + 46 * len(sets)
    lookup = {(task_set, condition): (correct, total) for task_set, condition, correct, total in rows}
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="MINT all-task success by task set and condition">',
             '<rect width="100%" height="100%" fill="white"/>',
             '<text x="24" y="32" font-family="Arial,sans-serif" font-size="20" font-weight="bold">MINT all-task success by task set and condition</text>']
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


def write_paired_heatmap(path: Path, rows):
    """rows: (task_set, comparison, n, difference, lower, upper)."""
    sets = list(dict.fromkeys(row[0] for row in rows))
    comparisons = list(dict.fromkeys(row[1] for row in rows))
    width, height = 160 + 220 * len(comparisons) + 15, 115 + 54 * len(sets)
    lookup = {(task_set, comparison): (n, diff, lo, hi)
              for task_set, comparison, n, diff, lo, hi in rows}
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="Matched-task accuracy differences in percentage points">',
             '<rect width="100%" height="100%" fill="white"/>',
             '<text x="24" y="30" font-family="Arial,sans-serif" font-size="20" font-weight="bold">Matched-task accuracy differences (percentage points)</text>',
             '<text x="24" y="52" font-family="Arial,sans-serif" font-size="12">First condition minus second; 95% paired bootstrap interval; n = matched tasks</text>']
    labels = {"75_25 − 50_50": "75/25 − 50/50", "25_75 − 50_50": "25/75 − 50/50",
              "75_25 − 25_75": "75/25 − 25/75",
              "50_50 − generic_50_50": "50/50 info − generic", "mean_informative − single_full": "3-split mean − single"}
    for j, comparison in enumerate(comparisons):
        parts.append(f'<text x="{160+j*220}" y="82" font-family="Arial,sans-serif" font-size="13">{escape(labels.get(comparison, comparison))}</text>')
    for i, task_set in enumerate(sets):
        y = 96 + 54 * i
        parts.append(f'<text x="24" y="{y+28}" font-family="Arial,sans-serif" font-size="14">{escape(task_set)}</text>')
        for j, comparison in enumerate(comparisons):
            x = 156 + 220 * j
            result = lookup.get((task_set, comparison))
            if result:
                n, diff, lo, hi = result
                color = '#d9eee2' if lo > 0 else '#f5e1dc' if hi < 0 else '#edf0f3'
                label = f'{diff*100:+.1f} pp [{lo*100:+.1f}, {hi*100:+.1f}]'
                detail = f'n={n}'
            else:
                color, label, detail = '#f3f3f3', 'pending', ''
            parts += [f'<rect x="{x}" y="{y}" width="212" height="47" fill="{color}"/>',
                      f'<text x="{x+6}" y="{y+20}" font-family="Arial,sans-serif" font-size="12">{escape(label)}</text>',
                      f'<text x="{x+6}" y="{y+38}" font-family="Arial,sans-serif" font-size="11">{detail}</text>']
    parts.append('</svg>')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('\n'.join(parts) + '\n')


def write_transition_chart(path: Path, totals):
    """Show outcome rates over eligible initial answers in completed revisions."""
    names = [name for name in CONDITIONS if name != "single_full"]
    series = (("repaired", "completed_initial_incorrect", "Incorrect → correct", "#298565"),
              ("unscored_to_correct", "completed_initial_unscored", "Unscored → correct", "#5595b5"),
              ("regressed", "completed_initial_correct", "Correct → wrong/unscored", "#c36b55"))
    width, height = 1100, 105 + 72 * len(names)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="Revision outcome rates by condition">',
             '<rect width="100%" height="100%" fill="white"/>',
             '<text x="24" y="31" font-family="Arial,sans-serif" font-size="20" font-weight="bold">Repair and regression rates</text>',
             '<text x="24" y="53" font-family="Arial,sans-serif" font-size="12">Numerator / eligible initial answers among completed revisions; task sets pooled descriptively</text>']
    for i, name in enumerate(names):
        y = 78 + 72 * i
        s = totals[name]
        parts.append(f'<text x="24" y="{y+19}" font-family="Arial,sans-serif" font-size="14">{escape(LABELS[name])}</text>')
        for j, (key, denominator_key, label, color) in enumerate(series):
            x = 270 + 275 * j
            count = s[key]
            denominator = s[denominator_key]
            fraction = count / denominator if denominator else 0
            value = f'{count}/{denominator} ({fraction:.1%})' if denominator else '0/0 (n/a)'
            parts += [f'<text x="{x}" y="{y-4}" font-family="Arial,sans-serif" font-size="11">{escape(label)}</text>',
                      f'<rect x="{x}" y="{y+6}" width="145" height="18" fill="#eef1f4"/>',
                      f'<rect x="{x}" y="{y+6}" width="{145*fraction:.1f}" height="18" fill="{color}"/>',
                      f'<text x="{x+152}" y="{y+20}" font-family="Arial,sans-serif" font-size="12">{value}</text>']
    parts.append('</svg>')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('\n'.join(parts) + '\n')
