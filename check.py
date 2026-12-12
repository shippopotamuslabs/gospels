"""Run from the submodule root. No consumer checkout or network needed."""
from pathlib import Path
import re


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def links(body):
    return re.findall(r'\[[^\]]+\]\(([^)]+)\)', body)


docs = {str(p): p.read_text(encoding='utf8') for p in Path('.').rglob('*.md') if '.git' not in p.parts}
for path, body in docs.items():
    for url in links(body):
        if not url.startswith(('https://', 'http://')):
            require((Path(path).parent / url.split('#')[0]).is_file(), (path, url))

routes = links(docs['AGENTS.md'])
contracts = {p for p in docs if p.startswith(('engineering/', 'design/', 'android/'))}
contracts.update(['rust.md', 'kotlin.md', 'dotnet.md', 'avalonia.md'])
require(sorted(routes) == sorted(contracts), 'Each contract needs one router entry')

# Preserve the role vocabulary independently of the editable color values.
roles = set('''bg-base bg-subtle surface-1 surface-2 surface-3 border-default border-strong
border-subtle text-primary text-high text-secondary text-tertiary text-faint accent-base
accent-hover accent-active accent-border-subtle accent-deep accent-muted-bg focus-ring
success-muted-green warning-amber danger-soft-red info-sky-blue bg-scrim surface-overlay'''.split())


def parse(raw):
    if re.fullmatch(r'#[0-9a-fA-F]{6}(?:[0-9a-fA-F]{2})?', raw):
        rgb = tuple(bytes.fromhex(raw[1:7]))
        return rgb, int(raw[7:] or 'ff', 16) / 255
    require(re.fullmatch(r'rgba\(\d+,\d+,\d+,0\.\d+\)', raw), raw)
    r, g, b, alpha = raw[5:-1].split(',')
    return tuple(bytes([int(r), int(g), int(b)])), float(alpha)


def luminance(rgb):
    def linear(x):
        x /= 255
        return x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4
    return sum(w * linear(c) for w, c in zip((.2126, .7152, .0722), rgb))


def contrast(a, b):
    lo, hi = sorted((luminance(a), luminance(b)))
    return (hi + .05) / (lo + .05)


rows = [line.strip('|').split('|') for line in docs['design/colors.md'].splitlines() if line.startswith('| ')][1:]
require(len(rows) == len(roles) and all(len(row) == 3 for row in rows), 'Expected 26 paired roles')
for mode, column in [('dark', 1), ('light', 2)]:
    palette = {row[0].strip(): parse(row[column].strip()) for row in rows}
    require(palette.keys() == roles, (mode, roles.symmetric_difference(palette)))
    dark = mode == 'dark'
    opacity = {'accent-muted-bg': .15 if dark else .12, 'focus-ring': .40 if dark else .60,
               'bg-scrim': .80 if dark else .45, 'surface-overlay': 242 / 255}
    for name, (rgb, alpha) in palette.items():
        require(alpha == opacity.get(name, 1), (name, 'check RGBA order and alpha'))
    canvas = palette['bg-base'][0]
    colors = {name: tuple(a*x + (1-a)*y for x, y in zip(rgb, canvas))
              for name, (rgb, a) in palette.items()}
    for name in ('accent-muted-bg', 'focus-ring'):
        require(palette[name][0] == palette['accent-base'][0], name)
    pairs = [('text-primary', 'bg-base', 4.5), ('text-secondary', 'bg-base', 4.5),
             ('accent-base', 'bg-base', 3), ('bg-base' if dark else 'surface-1', 'accent-base', 4.5),
             ('text-primary' if dark else 'accent-deep', 'accent-muted-bg', 4.5)]
    if not dark:
        pairs.extend([('warning-amber', 'surface-1', 4.5), ('border-strong', 'bg-base', 3)])
    for fg, bg, minimum in pairs:
        ratio = contrast(colors[fg], colors[bg])
        require(ratio >= minimum, (mode, fg, bg, ratio))
        print(mode, fg, bg, round(ratio, 2))

# Legacy figures model full applicable documents at 3ebd4d0, not observed sessions.
# New counts measure the selected files once. No local documents or examples.
scenarios = [
    ('Kotlin use case', 12338, 'kotlin engineering/principles engineering/failures android/architecture engineering/testing android/testing'),
    ('Compose button behavior + color', 15985, 'kotlin android/compose android/presentation design/identity design/colors engineering/testing android/testing'),
    ('Android copy', 1385, 'design/voice'),
    ('Rust native failure', 5344, 'rust engineering/principles engineering/failures engineering/testing'),
    ('Web landing page', 3925, 'design/identity design/colors design/voice'),
    ('Avalonia settings layout, no copy', 2543, 'dotnet avalonia design/identity design/colors'),
    ('Color role', 2543, 'design/identity design/colors'),
    ('Android test guidance', 4274, 'engineering/testing android/testing'),
    ('.NET library behavior', None, 'dotnet engineering/principles engineering/testing'),
]
words = {path: len(body.split()) for path, body in docs.items()}
print('Total Markdown:', sum(words.values()), 'including .NET:', words['dotnet.md'], 'Avalonia:', words['avalonia.md'])
for task, old, scope in scenarios:
    paths = {p + '.md' for p in scope.split()}
    require(paths <= contracts, task)
    total = words['AGENTS.md'] + sum(words[p] for p in paths)
    print(task, old or 'new', '->', total, f'{1-total/old:.0%} less' if old else '', scope)
