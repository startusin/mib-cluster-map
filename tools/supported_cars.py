#!/usr/bin/env python3
"""Write docs/SupportedCars.md, one row per firmware train.

    python3 -I tools/supported_cars.py           write the page
    python3 -I tools/supported_cars.py --check   exit 1 if it is out of date

config/profiles.conf says what the installer does on a train. What it cannot
say (the car's name, CarPlay confirmed by an owner) is docs/supported_cars.tsv.
A train in profiles.conf without a line there is an error, so a new one
cannot be forgotten.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONF, TSV, PAGE = ROOT / 'config/profiles.conf', ROOT / 'docs/supported_cars.tsv', ROOT / 'docs/SupportedCars.md'
TEXT = {'works': '**Works**', 'expected': 'Should work', 'trial': 'Trial',
        'update': 'Update first', 'unknown': 'Not known', 'no': 'No'}
GROUPS = ['VW', 'SEAT', 'Skoda', 'Audi', 'Porsche']


def plain(train):
    return re.sub(r'_[12]$', '', train)


def read_conf():
    profiles, words, carplay = {}, {}, set()
    for line in CONF.read_text().splitlines():
        f = line.split()
        if not f:
            continue
        if f[0] == 'profile':
            profiles[plain(f[1])] = f[2] == '1'
        elif f[0] == 'train':
            words[plain(f[1])] = f[2:]
        elif f[0] == 'carplay':
            carplay.add(plain(f[1]))
    return profiles, words, carplay


def route(train, w, aa, cp):
    """What the installer does about the cockpit dropping the map on a route."""
    if aa not in ('works', 'expected', 'trial') and cp not in ('works', 'expected', 'trial'):
        return ''
    # An A6/A7 C7.5 without its own train line gets it too (enable_hook.sh).
    if 'navignore' in w or ('_AU57x_' in train and not w):
        return 'Yes'
    if 'hidenav' in w:
        return 'CarPlay yes, Android Auto needs a setting'
    return 'Needs a setting'


def extras(w):
    out = []
    if {'arrows', 'info', 'infok3342'} & set(w):
        out.append('track and turn info')
    if 'aacover' in w:
        out.append('cover art')
    if {'wheelzoom', 'navasiazoom', 'vwwheelzoom'} & set(w):
        out.append('CarPlay wheel zoom')
    return ', '.join(out)


def build():
    profiles, words, carplay = read_conf()
    rows, seen, errors = {g: [] for g in GROUPS}, set(), []
    for n, line in enumerate(TSV.read_text().splitlines(), 1):
        if not line or line.startswith('#'):
            continue
        f = line.split('\t')
        if len(f) != 6:
            errors.append(f'{TSV.name}:{n}: {len(f)} columns, not 6')
            continue
        group, train, cars, aa, cp, note = f
        if group not in rows or train in seen or aa not in [*TEXT, '-'] or cp not in [*TEXT, '-']:
            errors.append(f'{TSV.name}:{n}: unknown group or word, or {train} twice')
            continue
        seen.add(train)
        w = words.get(train, [])
        if aa == '-':
            if train not in profiles and train not in words:
                errors.append(f'{TSV.name}:{n}: {train} is not in profiles.conf, so Android Auto needs a word')
                continue
            aa = 'works' if 'map' in w or profiles.get(train) else 'expected'
        if cp == '-':
            if any(re.match(r'carplay\d', x) for x in w):
                cp = 'works'
            elif train in carplay:
                cp = 'expected'
            else:
                errors.append(f'{TSV.name}:{n}: {train} has no carplay line, so CarPlay needs a word')
                continue
        note = re.sub(r'#(\d+)', r'[#\1](https://github.com/mib2h/mib2h-cluster-map/issues/\1)', note)
        rows[group].append(f'| `{train}` | {cars} | {TEXT[aa]} | {TEXT[cp]} | {route(train, w, aa, cp)} | {extras(w)} | {note} |')
    for t in sorted((set(profiles) | set(words) | carplay) - seen):
        if t.startswith('MHI2'):
            errors.append(f'{t} is in profiles.conf but not in docs/{TSV.name}: add its line')
    if errors:
        sys.exit('\n'.join(errors))
    out = ['<!-- Written by tools/supported_cars.py from config/profiles.conf and',
           'docs/supported_cars.tsv. Change those and run it again, not this page. -->',
           '# Supported cars', '',
           'Look up your **firmware train**, not your model: two cars of the same model',
           'can have different trains. See [How do I find my firmware train?](FAQ.md#find-train)',
           'A `_1` or `_2` at the end makes no difference.', '',
           'You need a digital cockpit that can show the car\'s own map. Trains that start',
           'with `MST2_` or `MHI2Q_`, MIB3 and MH2P are [not supported](FAQ.md#other-units).', '',
           '| Word | Meaning |', '|---|---|',
           '| **Works** | An owner has seen it on a car |',
           '| Should work | Checked against the firmware, or the same program as a car that works. No car has confirmed it: [tell us](https://github.com/mib2h/mib2h-cluster-map/issues/new?template=4-works.yml) |',
           '| Trial | Needs a trial line or its own settings, see the note or [Install](Install.md) |',
           '| Update first | Too old. Update the car\'s firmware, at your own risk |',
           '| Not known | Nobody has tried or checked it |', '',
           '**Stays on a route** is whether the map stays when the phone starts a route.',
           '"Needs a setting" is explained [here](FAQ.md#map-goes-on-route). **Extras** may need',
           'switching on: see [Features](Features.md).', '']
    for g in GROUPS:
        out += [f'## {g}', '', '| Train | Cars | Android Auto map | CarPlay map | Stays on a route | Extras | Note |',
                '|---|---|---|---|---|---|---|', *rows[g], '']
    out += ['## My train is not here', '',
            'Install the latest release anyway. On firmware it does not know, it installs',
            'nothing and collects the files we need. Then open an',
            '[Add my car](https://github.com/mib2h/mib2h-cluster-map/issues/new?template=2-add-my-car.yml) issue.', '']
    return '\n'.join(out), len(seen)


page, count = build()
if '--check' in sys.argv[1:]:
    if not PAGE.exists() or PAGE.read_text() != page:
        sys.exit('docs/SupportedCars.md is out of date: run python3 -I tools/supported_cars.py')
    print(f'supported cars: {count} trains, page up to date')
else:
    PAGE.write_text(page)
    print(f'supported cars: {count} trains written')
