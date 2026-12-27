"""Read texture archives (.txd)."""
import struct
from osa_files import *
def built(root, name):
    """Return the file as OSA generates it from its packages, or None when the
    packages it belongs to are not installed.

    Each line of the index is "package numbers|offset:size|offset:size|kind".
    The first part is for when one of the packages is installed, the second
    for when none is. The data of a single package is in its own folder.
    """
    if root == 'OSA':
        for q in ('gta3.img', 'gta_int.img'):
            path = S + 'OSA/OSA.generated/models/' + q + '/' + name
            if os.path.exists(path):
                return open(path, 'rb').read()
    packages, files = index(root)
    lines = next(l for k, l in files.items() if k.split('/')[-1] == name)
    out = b''
    for line in lines:
        ids, yes, no = line.split('|')[:3]
        numbers = [int(i) for i in ids.split(',')] if ids else []
        source, span = S + root + '/resources.osa', yes
        if numbers and not any(os.path.isdir(S + 'OSA/' + packages[i]) for i in numbers):
            span = no
        elif len(numbers) == 1:
            source = S + root + '/' + packages[numbers[0]] + '/resources.osa'
        offset, size = map(int, span.split(':'))
        if size:
            with open(source, 'rb') as h:
                h.seek(offset)
                out += h.read(size)
    return out or None


def texs(b):
    t,n,v=struct.unpack_from('<III',b); assert t==0x16,hex(t)
    o=12;end=len(b) if n+12<200 else 12+n;r={}
    while o+12<=end:
        t,n,_=struct.unpack_from('<III',b,o)
        if t==0x15: r[b[o+24+8:o+24+40].split(b'\0')[0].decode('latin1').lower()]=b[o:o+12+n]
        o+=12+n
    return r
R=M+'RoSA Project Evolved/'
EXT=R+'RoSA Project Evolved -  Exterior/Files/models/rosa_evolved_a.img'; INT=R+'RoSA Project Evolved - Interior/Files/models/proper_interior_retex.img'
def dims(t): return struct.unpack_from('<IHHBBBB',t,24+72)
