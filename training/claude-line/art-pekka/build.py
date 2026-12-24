from PIL import Image,ImageDraw,ImageFilter,ImageEnhance,ImageChops
import numpy as np, math
from view import m,W,cell
Q=3
def poly(im,pts,feather=.7):
    k=Image.new('L',(im.width*Q,im.height*Q),0);ImageDraw.Draw(k).polygon([(x*Q,y*Q) for x,y in pts],fill=255)
    k=k.resize(im.size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(feather));o=im.copy();o.putalpha(ImageChops.multiply(im.getchannel('A'),k));return o
def nowhite(im,box): # the white leftovers between arm and body
    a=np.array(im);x0,y0,x1,y1=box;s=a[y0:y1,x0:x1];w=(s[...,:3].min(-1)>120);w=np.array(Image.fromarray((w*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)))>0;s[...,3][w]=0;return Image.fromarray(a)
def move(im,dx=0,dy=0,rot=0,c=(0,0),sc=1,br=1):
    if br!=1:
        a=im.getchannel('A');im=ImageEnhance.Brightness(im.convert('RGB')).enhance(br).convert('RGBA');im.putalpha(a)
    t=math.radians(rot);co,si=math.cos(t)/sc,math.sin(t)/sc;X,Y=c[0]+dx,c[1]+dy # rot>0 = clockwise on screen
    a=np.array(im).astype('float32');a[...,:3]*=a[...,3:]/255 # no dark or light fringe
    ch=[Image.fromarray(a[...,i]).transform(im.size,Image.AFFINE,(co,si,c[0]-co*X-si*Y,-si,co,c[1]+si*X-co*Y),Image.BICUBIC) for i in range(4)]
    b=np.stack([np.array(q) for q in ch],-1);al=np.clip(b[...,3:],0,255);b[...,:3]=np.where(al>0,b[...,:3]*255/np.maximum(al,1),0);b[...,3:]=al;return Image.fromarray(np.clip(b,0,255).astype('uint8'))
raw1=cell(1);f1,f3=nowhite(raw1,(118,255,142,300)),cell(3)
SW=[(112,297),(152,303),(152,322),(250,398),(260,450),(225,462),(120,395),(108,405),(82,392),(84,366),(98,340),(108,318)]
sword=poly(raw1,SW)
TOR=[(0,0),(386,0),(386,335),(266,335),(260,346),(238,341),(205,332),(182,318),(165,304),(150,302),(120,298),(112,318),(98,345),(90,352),(0,352)]
torso=poly(f1,TOR)
BL=[(96,396),(116,378),(150,391),(196,408),(163,427),(134,436),(114,434),(118,462),(74,462),(74,405)]
FL=[(206,411),(222,409),(243,396),(246,380),(262,384),(262,402),(292,424),(292,462),(222,462),(222,436),(211,424)]
bl,fl=poly(f3,BL,.5),poly(f3,FL,.5)
SK=[(110,300),(262,300),(272,350),(270,384),(246,382),(243,398),(222,411),(200,411),(150,393),(112,378)]
skirt=poly(f3,SK,.6)
def leg(L,**k): # a second copy pushed up under the skirt so a turned leg never shows a gap
    y0=430 if L is bl else 412;top=L.copy();top.paste((0,0,0,0),(0,y0,386,460));up=move(top,dy=-16);up.alpha_composite(L);return move(up,**k)
def frame(front,back,near_front,body,swd,tilt=0):
    """front/back: dict for the leg pictures; near_front: which one is nearer to us (drawn over the skirt)"""
    o=Image.new('RGBA',(386,460));B=dict(dy=body)
    far,near=((back,front) if near_front else (front,back))
    farL,nearL=((bl,fl) if near_front else (fl,bl))
    o.alpha_composite(leg(farL,**far));
    o.alpha_composite(leg(nearL,**near));o.alpha_composite(move(skirt,dy=body-20))
    o.alpha_composite(move(torso,dx=-10,dy=body,rot=tilt,c=(190,340)))
    o.alpha_composite(move(sword,dx=-10,dy=body,rot=swd,c=(100,345)))
    return o
hipB,hipF=(150,385),(235,385)
A =frame(dict(dx=8,br=.66),dict(dx=-4),False,24,-34,4)
P1=frame(dict(dx=-38,rot=10,c=hipF,br=.66),dict(dx=34,dy=-20,rot=-34,c=hipB),False,8,-40,-1)
B =frame(dict(dx=6,dy=2,c=hipF,sc=1.08),dict(dx=14,dy=-9,c=hipB,br=.6),True,24,-24,4)
P2=frame(dict(dx=-46,rot=8,c=hipF,sc=1.06),dict(dx=62,dy=-26,rot=-34,c=hipB,br=.6),True,8,-40,-1)
def attack(): # 3: rejoin the cut-off blade tip and pommel that sat in the neighbours' cells; 4: remove the pommel scrap
    a=Image.new('RGBA',(386,460));t=cell(2).crop((280,70,334,135));a.alpha_composite(t,(79-54+1,70+25));a.alpha_composite(cell(3))
    p=cell(4);a.alpha_composite(p.crop((4,160,14,200)),(308,159));p.paste((0,0,0,0),(0,150,14,210));return a,p
S3,S4=attack()
def sheet():
    o=Image.new('RGBA',(386*7,460))
    for i,c in enumerate([nowhite(cell(0),(118,250,150,300)),A,B,S3,S4,P1,P2]):o.paste(c,(i*386,0))
    return o
if __name__=='__main__':
    sh=sheet();sh.save('pekka7.webp',quality=90,method=6);o=Image.new('RGBA',sh.size,(90,170,90,255));o.alpha_composite(sh);o.convert('RGB').save('try.png')
    b=[]
    for c in [A,P1,B,P2]:
        g=Image.new('RGBA',(386,460),(90,170,90,255));g.alpha_composite(c);b.append(g.resize((193,230),3).convert('RGB'))
    b[0].save('walk.gif',save_all=True,append_images=b[1:],duration=185,loop=0)
