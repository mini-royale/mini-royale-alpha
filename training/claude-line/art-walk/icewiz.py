from puppet import *
f=pad(clean(nowhite(cell('icewizard',1),(352,296,376,348),165,5)));G=449
LEG=[(300,345),(352,338),(362,360),(371,384),(377,399),(392,394),(397,376),(422,398),(420,414),(372,455),(332,455),(329,425),(312,413),(312,395),(300,372)]
STAFF=[(366,102),(376,50),(446,50),(446,160),(420,172),(424,215),(424,285),(404,290),(387,374),(383,381),(374,381),(368,374),(374,300),(372,283),(362,272),(364,232),(372,221),(379,219),(379,165),(362,142)]
BODY=[(170,0),(358,60),(371,92),(369,112),(361,128),(361,165),(374,214),(368,226),(366,262),(372,284),(374,308),(362,309),(352,297),(367,342),(366,366),(361,377),(340,381),(326,389),(317,400),(312,408),(252,408),(244,399),(200,400),(196,404),(60,404),(60,280),(170,240)]
leg=poly(f,LEG);staff=poly(f,STAFF);body=poly(f,BODY)
up=poly(f,[(300,345),(352,338),(362,360),(364,374),(312,380),(300,372)]);L=Image.new('RGBA',f.size)
for k in (44,30,15): L.alpha_composite(move(up,dy=-k))
L.alpha_composite(leg);HIP=(322,318)
def one(hip,rot,lift,br,dy): # planted foot sits on the ground line
    o=move(L,dx=hip-HIP[0],rot=rot,c=HIP,br=br);return move(o,dy=(G-lift)-bottom(o))
def gait(p): # p 0..1: heel down in front, roll back under him, push off, swing through lifted
    p%=1
    if p<.55: q=p/.55;return -6+48*q,0
    q=(p-.55)/.45;return 42-48*sm(q)+6*math.sin(q*math.pi),22*math.sin(q*math.pi)
def frame(t):
    o=Image.new('RGBA',f.size);b=math.cos(4*math.pi*(t-.02));dy=-7+8*b;s=math.sin(2*math.pi*t)   # low at each heel strike, high while the legs pass
    ra,la=gait(t+.5);rb,lb=gait(t)
    o.alpha_composite(one(300-17*math.cos(2*math.pi*t),ra,la,.62,0));o.alpha_composite(one(290+17*math.cos(2*math.pi*t),rb,lb,1,0))
    tilt=1.5+2.6*s;c=(285,400)
    def fl(X,Y):
        th=math.radians(tilt);u,v=X-c[0],(Y-c[1]-dy)/(1-.022*b);x=c[0]+math.cos(th)*u+math.sin(th)*v;y=c[1]-math.sin(th)*u+math.cos(th)*v
        cape=sm((205-x)/135)*sm((y-255)/60);lag=np.sin(4*math.pi*t-1.3-(205-x.clip(60,205))/70)
        hat=sm((250-x)/60)*sm((95-y)/50);arm=np.exp(-((x-214)**2+(y-318)**2)/(2*33**2));be=np.exp(-((x-335)**2+(y-285)**2)/(2*30**2))
        return x-arm*(-13*math.cos(2*math.pi*t))-be*3.5*math.sin(4*math.pi*t-1)-cape*4*lag, y-cape*13*lag+hat*7*math.sin(4*math.pi*t-1.1)-arm*3*b
    B=warp(body,fl)
    o.alpha_composite(B);o.alpha_composite(move(staff,dx=5*math.cos(2*math.pi*t)+2.2*s,dy=dy*1.1-3-3*math.cos(2*math.pi*t),rot=5*math.cos(2*math.pi*t),c=(385,252)));return o
N=12;F=[frame(i/N) for i in range(N)]
if __name__=='__main__': show(F,'/tmp/claude-0/s/467028420261/scratchpad/art/iw',h=400,ms=90)
