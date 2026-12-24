# sheet.py <out dir>: poses: 0 stand, 3 wind-up, 4 hit, walk = 1,2,5..10; every pose same head size, same spot, same ground line
import sys,json;from puppet import *;import icewiz,goblin,speargob
# per pose: size factor, x of the body middle in the drawing
FIT={'icewizard':([(1,245),(1,283),(1,267),(1.22,242),(1,153)],(1,283)),'goblins':([(1,180),(1,183),(1,183),(.98,180),(.95,183)],(1,183)),'speargobs':([(1,178),(1,183),(1,183),(1,170),(1.03,137)],(1,183))}
PAPER={('goblins',0):[(112,225,152,312),(220,225,264,318)],('goblins',3):[(85,92,138,195)],('goblins',4):[(46,100,150,192),(255,232,325,264)],('speargobs',0):[(222,220,264,285)],('speargobs',1):[(208,140,238,176)],('speargobs',2):[(208,140,238,176)]}
info={}
for k,F in (('icewizard',icewiz.F),('goblins',goblin.F),('speargobs',speargob.F8)):
    P=[]
    for i in range(5):
        c=cell(k,i)
        for b in PAPER.get((k,i),[]): c=nowhite(c,b,200,5)
        P.append((pad(clean(c,3,600)),)+FIT[k][0][i])
    W=[(x,)+FIT[k][1] for x in F];P=[P[0],W[0],W[1],P[3],P[4]]+W[2:];up=half=0;Q=[]
    for im,s,ax in P:
        im=im.resize((round(im.width*s*.6),round(im.height*s*.6)),1);x0,y0,x1,y1=im.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox();cx=(ax+OX)*s*.6;base=(454+OY)*s*.6
        half=max(half,cx-x0,x1-cx);up=max(up,base-y0);Q.append((im,cx,base))
    half=int(half)+4;H=int(up)+4+5;o=Image.new('RGBA',(2*half*len(P),H))
    for i,(im,cx,base) in enumerate(Q):
        t=Image.new('RGBA',(2*half,H));t.paste(im,(round(half-cx),round(H-5-base)));o.paste(t,(i*2*half,0))
    o.save(sys.argv[1]+'/'+k+'.webp',quality=88,method=6);info[k]=round(H/276,4);print(k,2*half,H,'aspect',round(2*half/H,2),len(open(sys.argv[1]+'/'+k+'.webp','rb').read())//1024,'KB')
    g=Image.new('RGB',(2*half*8,H*2),(96,170,90));g.paste(o,(0,0),o);r=o.crop((2*half*8,0,2*half*len(P),H));g.paste(r,(0,H),r);g.save(sys.argv[1]+'/'+k+'.png')
json.dump(info,open(sys.argv[1]+'/scale.json','w'))
