"""Build the App Recipes Interiors Patch, a Mod Loader folder that lets Open
San Andreas (OSA), Enterable Hidden Interiors Repatched (EHI), RoSA Evolved
and SA-TrafficEnhanced work together. None of those mods is changed.

    python -I build.py <unpacked OSA archive> <game folder> <output folder>

Run it again after updating any of these mods.
"""
import os
import re
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import osa_files as f

f.S = sys.argv[1].rstrip('/\\') + '/'
f.G = sys.argv[2].rstrip('/\\') + '/models/'
f.M = sys.argv[2].rstrip('/\\') + '/modloader/'
import compare
import textures as t

OUT = sys.argv[3].rstrip('/\\') + '/'
EHI = f.M + 'Enterable Hidden Interiors Repatched/'
PATCH = 'Proper Fixes + OSA'
# Textures that OSA redraws differ from the game's by more than this. The
# smaller differences come from compressing the same picture again.
REDRAWN = 9


def write(path, data):
    os.makedirs(os.path.dirname(OUT + path), exist_ok=True)
    with open(OUT + path, 'wb') as h:
        h.write(data)


def doors():
    """Move the EHI doors that lead into rooms OSA builds in place. OSA moves
    the doors of the original game in the same way."""
    boxes, section = [], None
    for line in open(f.S + 'OSA/OSAScripts.ini', encoding='cp1252'):
        if m := re.match(r'\[(.*)\]', line):
            section = m[1]
        elif section and section.startswith('Indoor.') and (m := re.match(r'Box=([-\d., ]+)', line)):
            boxes.append((section[7:], [float(x) for x in m[1].split(',')[:6]]))
    rules, in_doors = [], False
    for line in open(EHI + 'data/maps/EHI/EHI.ipl', encoding='cp1252'):
        line = line.split('#')[0].strip()
        if line.lower() in ('enex', 'end'):
            in_doors = line.lower() == 'enex'
        elif in_doors and line:
            c = [x.strip() for x in line.split(',')]
            x, y, z = map(float, c[:3])
            rooms = {n for n, b in boxes if z < 900 and all(
                b[i] - 3 <= p <= b[i + 3] + 3 for i, p in enumerate((x, y, z)))}
            if rooms:
                rules.append((c[13].strip('"'), c[0], c[1], ', '.join(sorted(rooms))))
    text = ['; Built by App Recipes. OSA reads this file from every folder next to its own.',
            '; These doors of Enterable Hidden Interiors lead into rooms that OSA has in place.', '[Map]']
    for name, x, y, rooms in rules:
        text += ['; ' + rooms, f'Enex={name}, {x}, {y}, -100']
    write('OSAAddon.ini', '\r\n'.join(text + ['']).encode('cp1252'))
    return rules


def collision():
    """Use the OSA collision of Sweet's house. EHI changes nothing else in this
    file, and OSA replaces the house."""
    name = 'int_la_2.col'
    osa = t.built(PATCH, name)
    base = f.models(f.img(f.M + 'Proper Fixes/gta_int.img', name))
    ehi = f.models(open(EHI + 'models/gta_int.img/' + name, 'rb').read())
    changed = {k for k in ehi if ehi[k] != base.get(k)}
    assert changed <= {'sweets_room', 'arsehole', 'sweetshall', 'sweetsmain'}
    write('models/gta_int.img/' + name, osa)
    return len(f.models(osa))


def paths():
    """Put the footpath positions OSA moves in the SA-TrafficEnhanced file."""
    name = 'nodes22.dat'
    game = f.img(f.G + 'gta3.img', name)
    osa = open(f.S + 'OSA/OSA.generated/models/gta3.img/' + name, 'rb').read()
    traffic = open(f.M + 'SA-TrafficEnhanced/gta3.img/' + name, 'rb').read()
    count = struct.unpack_from('<I', game)[0]
    assert struct.unpack_from('<I', traffic)[0] == struct.unpack_from('<I', osa)[0] == count
    end = 20 + 28 * count
    out, moved = bytearray(traffic), set()
    for i in range(20, end):
        if osa[i] != game[i]:
            assert traffic[i] == game[i]
            out[i] = osa[i]
            moved.add((i - 20) // 28)
    assert osa[end:len(game)].rstrip(b'\0') == game[end:].rstrip(b'\0')
    write('models/gta3.img/' + name, bytes(out))
    return len(moved)


def merged_textures():
    """Keep the RoSA textures and add the ones that OSA adds or redraws."""
    report = []
    for path in f.index(PATCH)[1]:
        name = path.split('/')[-1]
        if not name.endswith('.txd') or name.startswith('osa'):
            continue
        if t.built(PATCH, name) is None:
            continue
        rosa_file = f.img(t.EXT, name) or f.img(t.INT, name)
        rosa = t.texs(rosa_file)
        game = t.texs(f.img(f.G + 'gta3.img', name) or f.img(f.G + 'gta_int.img', name))
        osa, patched = t.texs(t.built('OSA', name)), t.texs(t.built(PATCH, name))
        added = [k for k in patched if k not in game]
        redrawn = [k for k in osa if k in game and max(compare.delta(osa[k], game[k])) > REDRAWN]
        out = dict(rosa)
        out.update({k: patched[k] for k in added + redrawn})
        version = struct.unpack_from('<I', rosa_file, 8)[0]
        device = struct.unpack_from('<H', rosa_file, 26)[0]
        body = struct.pack('<IIIHH', 1, 4, version, len(out), device) + b''.join(out.values())
        body += struct.pack('<III', 3, 0, version)
        data = struct.pack('<III', 0x16, len(body), version) + body
        assert list(t.texs(data)) == list(out)
        data += b'\0' * (-len(data) % 2048)
        write(path, data)
        report.append((name, len(rosa), len(added), redrawn))
    return report


for rule in doors():
    print('door', *rule)
print('collision models:', collision())
print('footpath points from OSA:', paths())
for line in merged_textures():
    print('textures', *line)
