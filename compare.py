"""Compare the pictures of two textures."""
import struct
from textures import *
import numpy as np
def dec(t):
    plat,filt=struct.unpack_from('<II',t,24)
    fmt,d3d=struct.unpack_from('<I4s',t,24+72); w,h,dep,lev,typ,comp=struct.unpack_from('<HHBBBB',t,24+80)
    o=24+88
    pal=None
    if fmt&0x2000: pal=np.frombuffer(t,np.uint8,1024,o).reshape(256,4); o+=1024
    n=struct.unpack_from('<I',t,o)[0]; b=np.frombuffer(t,np.uint8,n,o+4)
    if pal is not None: return pal[b[:w*h]].reshape(h,w,4).astype(int),(w,h,'pal')
    dx=d3d if plat==9 else {1:b'DXT1',3:b'DXT3',5:b'DXT5'}.get(comp,b'')
    if dx[:3]==b'DXT':
        bs=8 if dx==b'DXT1' else 16; bw,bh=max(1,w//4),max(1,h//4); B=b[:bw*bh*bs].reshape(-1,bs); c=B[:,-8:]
        c0=c[:,0].astype(int)|c[:,1].astype(int)<<8; c1=c[:,2].astype(int)|c[:,3].astype(int)<<8
        rgb=lambda v:np.stack([(v>>11)*255//31,((v>>5)&63)*255//63,(v&31)*255//31],-1)
        a,z=rgb(c0),rgb(c1); four=(c0>c1)|(bs==16); f=four[:,None]
        P=np.stack([a,z,np.where(f,(2*a+z)//3,(a+z)//2),np.where(f,(a+2*z)//3,0)],1)
        A=np.full((len(B),4),255); A[:,3]=np.where(four,255,0)
        bits=(c[:,4].astype(np.int64)|c[:,5].astype(np.int64)<<8|c[:,6].astype(np.int64)<<16|c[:,7].astype(np.int64)<<24)
        ix=np.stack([(bits>>(2*i))&3 for i in range(16)],1); r=np.arange(len(B))[:,None]
        px=np.concatenate([P[r,ix],A[r,ix][...,None]],-1)
        if dx==b'DXT3':
            al=np.stack([(B[:,i//2]>>(4*(i%2)))&15 for i in range(16)],1)*17; px[...,3]=al
        if dx==b'DXT5':
            a0,a1=B[:,0].astype(int),B[:,1].astype(int); ab=sum(B[:,2+i].astype(np.int64)<<(8*i) for i in range(6)); g=a0>a1
            T=[a0,a1]+[np.where(g,((7-i)*a0+i*a1)//7,(((5-i)*a0+i*a1)//5) if i<5 else (0 if i==5 else 255)) for i in range(1,7)]
            T=np.stack(T,1); px[...,3]=T[r,np.stack([(ab>>(3*i))&7 for i in range(16)],1)]
        im=px.reshape(bh,bw,4,4,4).transpose(0,2,1,3,4).reshape(bh*4,bw*4,4); return im[:h,:w],(w,h,dx.decode())
    if len(b)>=w*h*4 and dep==32:
        im=b[:w*h*4].reshape(h,w,4)[...,[2,1,0,3]].astype(int); im=im.copy()
        if not (fmt&0xf00)==0x500: im[...,3]=255
        return im,(w,h,'raw')
    if dep==16: 
        v=np.frombuffer(b[:w*h*2].tobytes(),'<u2').reshape(h,w).astype(int); return np.stack([(v>>11)*8,((v>>5)&63)*4,(v&31)*8,0*v+255],-1),(w,h,'16 %x'%fmt)
    raise ValueError((hex(fmt),d3d,w,h,dep,comp,len(b)))
def down(im,w,h):
    H,W=im.shape[:2]
    if (W,H)==(w,h): return im
    fy,fx=H//h,W//w
    if fy<1 or fx<1: return None
    return im[:h*fy,:w*fx].reshape(h,fy,w,fx,4).mean((1,3))
def delta(a,b):
    x,_=dec(a); y,_=dec(b); h=min(x.shape[0],y.shape[0]); w=min(x.shape[1],y.shape[1]); x,y=down(x,w,h),down(y,w,h)
    return float(abs(x[...,:3]-y[...,:3]).mean()),float(abs(x[...,3]-y[...,3]).mean())
