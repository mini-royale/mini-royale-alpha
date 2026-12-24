# puppet.py: cut a drawing into parts and move them (no new painting). Angles: + = clockwise on screen
from PIL import Image,ImageDraw,ImageFilter,ImageChops
import numpy as np,math,sys
from scipy.ndimage import map_coordinates,label
ART='/tmp/claude-0/s/467028420261/scratchpad/art/art/'
OX,OY=70,70 # spare room round the drawing; all coordinates below stay those of the original cell
def pad(im): o=Image.new('RGBA',(im.width+2*OX,im.height+OY+50));o.paste(im,(OX,OY));return o
def cell(f,i,n=5):
    I=Image.open(ART+f+'.webp').convert('RGBA');W=I.width/n;return I.crop((round(i*W),0,round((i+1)*W),I.height))
def clean(im,er=5,minblob=2500): # drop loose specks, shave the ragged rim, soften the edge
    a=np.array(im);m=a[...,3]>128;l,n=label(m);s=np.bincount(l.ravel());keep=np.isin(l,[i for i in range(1,n+1) if s[i]>=minblob])
    k=Image.fromarray((keep*255).astype('uint8')).filter(ImageFilter.MinFilter(er));k=k.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5)) if 0 else k
    k=k.filter(ImageFilter.GaussianBlur(1.1));a[...,3]=np.array(k);return Image.fromarray(a)
def poly(im,pts,f=.8):
    Q=3;k=Image.new('L',(im.width*Q,im.height*Q),0);ImageDraw.Draw(k).polygon([((x+OX)*Q,(y+OY)*Q) for x,y in pts],fill=255);k=k.resize(im.size,1).filter(ImageFilter.GaussianBlur(f));o=im.copy();o.putalpha(ImageChops.multiply(im.getchannel('A'),k));return o
def warp(im,fn): # fn(X,Y) -> where each output pixel comes from
    a=np.array(im).astype('float32');a[...,:3]*=a[...,3:]/255;Y,X=np.mgrid[0:im.height,0:im.width].astype('float32');sx,sy=fn(X-OX,Y-OY);sx=sx+OX;sy=sy+OY
    b=np.stack([map_coordinates(a[...,i],[sy,sx],order=1,mode='constant') for i in range(4)],-1);al=np.clip(b[...,3:],0,255);b[...,:3]=np.where(al>0,b[...,:3]*255/np.maximum(al,1),0);b[...,3:]=al;return Image.fromarray(np.clip(b,0,255).astype('uint8'))
def move(im,dx=0,dy=0,rot=0,c=(0,0),sx=1,sy=1,br=1):
    t=math.radians(rot);co,si=math.cos(t),math.sin(t)
    def f(X,Y): u,v=X-c[0]-dx,Y-c[1]-dy;return c[0]+(co*u+si*v)/sx,c[1]+(-si*u+co*v)/sy
    o=warp(im,f)
    if br!=1: a=np.array(o).astype('float32');a[...,:3]*=[br,br,min(1,br*1.06)];o=Image.fromarray(a.astype('uint8'))
    return o
def bottom(im): return im.getchannel('A').point(lambda v:255 if v>90 else 0).getbbox()[3]-OY
sm=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1))
def show(frames,fn,bg=(96,170,90),h=300,ms=80):
    b=[]
    for c in frames: g=Image.new('RGBA',c.size,bg+(255,));g.alpha_composite(c);b.append(g.resize((round(c.width*h/c.height),h),1).convert('RGB'))
    b[0].save(fn+'.gif',save_all=True,append_images=b[1:],duration=ms,loop=0);n=len(b);r=(n+3)//4;s=Image.new('RGB',(b[0].width*4,h*r),bg)
    for i,x in enumerate(b): s.paste(x,(i%4*x.width,i//4*h))
    s.save(fn+'.png')

def nowhite(im,box,lo=150,grow=5): # leftover white paper between limbs
    a=np.array(im);x0,y0,x1,y1=box;q=a[y0:y1,x0:x1];w=(q[...,:3].min(-1)>lo)&(np.ptp(q[...,:3].astype(int),axis=-1)<45);w=np.array(Image.fromarray((w*255).astype('uint8')).filter(ImageFilter.MaxFilter(grow)))>0;q[...,3][w]=0;return Image.fromarray(a)
