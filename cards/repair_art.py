#!/usr/bin/env python3
"""Repairs Muse's sliced strips without repainting: bridges the erased ~16 px strips, separates the poses, spaces them evenly.
Writes cards/art-fixed/*.webp. Delete a file there once Muse uploads an uncut version."""
import os, numpy as np
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__)); os.makedirs(H+'/art-fixed',exist_ok=True)
def load(k): return np.array(Image.open(f'{H}/../art/{k}.webp').convert('RGBA')).astype(float)
def bridge(a, l, r):  # columns l..r-1 are empty: blend row by row from the last to the next painted column
    L,R=a[:,l-1].copy(),a[:,r].copy()
    for x in range(l,r):
        t=(x-l+1)/(r-l+1); both=(L[:,3]>60)&(R[:,3]>60); c=L*(1-t)+R*t
        a[both,x]=c[both]
def save(k, poses):
    mid=[int((p[:,:,3].sum(0)*np.arange(p.shape[1])).sum()/p[:,:,3].sum()) for p in poses]  # line poses up on their body, so nobody jumps sideways
    half=max(max(m,p.shape[1]-m) for m,p in zip(mid,poses))+14; cw=2*half; out=np.zeros((460,cw*len(poses),4))
    for i,p in enumerate(poses):
        x=i*cw+half-mid[i]; out[:,x:x+p.shape[1]]=p
    Image.fromarray(out.clip(0,255).astype('uint8'),'RGBA').save(f'{H}/art-fixed/{k}.webp','WEBP',quality=92,method=6); print(k,len(poses),'poses',out.shape[:2])
def split(a, n):  # connected figures; small loose bits (sparks, shards) join the nearest figure
    m=a[:,:,3]>40; lab,c=nd.label(nd.binary_dilation(m,iterations=1)); size=nd.sum(m,lab,range(1,c+1)); big=sorted(np.argsort(size)[-n:]+1,key=lambda i:nd.center_of_mass(lab==i)[1])
    dist=np.stack([nd.distance_transform_edt(lab!=b) for b in big]); near=dist.argmin(0); poses=[]
    for i in range(n):
        p=a.copy(); own=np.zeros(m.shape,bool)
        for j in range(1,c+1):
            s=lab==j
            if (j==big[i]) or (j not in big and np.bincount(near[s],minlength=n).argmax()==i): own|=s
        p[~own]=0; xs=np.where(own.any(0))[0]; poses.append(p[:,xs[0]:xs[-1]+1])
    return poses
for k in('icewizard','princess'):
    a=load(k); col=a[:,:,3].max(0)>24; e=np.where(~col)[0]
    for g in np.split(e,np.where(np.diff(e)>1)[0]+1):
        if g[0]>0 and g[-1]<a.shape[1]-1 and len(g)<=26: bridge(a,g[0],g[-1]+1)
    save(k,split(a,5))
a=load('darkprince'); cuts=[(0,307),(307,613),(613,920),(920,1227),(1227,1533),(1533,1840)]; P=[a[:,x0:x1] for x0,x1 in cuts]; P=[p[:,np.where(p[:,:,3].max(0)>24)[0][0]:np.where(p[:,:,3].max(0)>24)[0][-1]+1] for p in P]
ref=P[0]
def tail(p, y0):  # borrow the missing back end of the horse from pose 1: best overlap of the shared horse body decides the shift
    best=None
    for dx in range(0,70):
        for dy in range(-14,15,2):
            w=110; q=np.roll(ref,dy,0)[y0:440,dx:dx+w]; t=p[y0:440,:w]; both=(q[:,:,3]>200)&(t[:,:,3]>200)
            if both.sum()<4000: continue
            s=np.abs(q[both][:,:3]-t[both][:,:3]).mean()
            if best is None or s<best[0]: best=(s,dx,dy)
    s,dx,dy=best; add=np.roll(ref,dy,0)[:,:dx].copy(); add[:max(0,y0)]=0; print('  tail shift',best); return np.concatenate([add,p],1)
P[1]=tail(P[1],60); P[2]=tail(P[2],60); P[3]=tail(P[3],285)
save('darkprince',P)
