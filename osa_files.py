"""Read the packed files of Open San Andreas and the game archives.

build.py sets S (unpacked OSA archive), G (game models folder) and M (Mod
Loader folder) before it imports the other modules.
"""
import os
import struct

S = G = M = ''
def index(root):
    d=open(S+root+'/packages.osa','rb').read().decode('latin1').replace('\r\n','\n'); L=d.split('\n')
    pk=L[1].split('|'); res={}; cur=None
    for l in L[2:]:
        if l.startswith('>'): cur=l[1:].lower(); res[cur]=[]
        elif cur and l: res[cur].append(l)
    return pk,res
def models(b):
    o=0;r={}
    while o+32<=len(b) and b[o:o+3] in(b'COL',):
        n=struct.unpack_from('<I',b,o+4)[0]; r[b[o+8:o+30].split(b'\0')[0].decode('latin1').lower()]=b[o+32:o+8+n]; o+=8+n
    return r
def img(p,n):
    with open(p,'rb') as h:
        h.read(4); c=struct.unpack('<I',h.read(4))[0]; t=h.read(32*c)
        for i in range(c):
            o,s,_,nm=struct.unpack_from('<IHH24s',t,32*i)
            if nm.split(b'\0')[0].decode('latin1').lower()==n: h.seek(o*2048); return h.read(s*2048)
