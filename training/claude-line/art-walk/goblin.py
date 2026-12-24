from puppet import *
f1=pad(clean(cell('goblins',1),5,3000));f2=pad(clean(cell('goblins',2),5,3000));big=lambda im:im;G=452
UP=[(100,0),(303,0),(309,95),(309,150),(262,160),(254,200),(246,214),(236,232),(214,262),(206,300),(196,306),(182,306),(160,300),(150,318),(122,312),(104,312),(84,318),(84,300),(98,284),(98,256),(114,252),(120,205),(116,200),(116,164),(126,150),(100,130)]
upper=poly(f1,UP)
ARM=[(158,190),(150,212),(130,214),(120,199),(92,199),(76,214),(84,220),(72,240),(78,276),(70,284),(104,362),(94,362),(40,302),(20,275),(18,225),(40,200),(60,176),(90,160),(140,158),(155,170)]
arm=poly(f1,ARM);SH=(140,184)
farm=poly(f1,[(238,190),(262,205),(284,228),(345,222),(345,290),(280,290),(258,262),(234,236)]);FS=(244,208)
TH=[(138,330),(150,322),(182,326),(206,334),(226,346),(241,366),(240,392),(204,392),(196,374),(180,368),(150,360)]
SH_=[(200,362),(236,362),(242,384),(243,408),(235,412),(235,432),(262,422),(272,430),(270,461),(178,461),(180,434),(188,412),(178,404),(190,382)]
th=poly(f2,TH);sh=poly(f2,SH_);HIP=(158,338);KN=(217,370)
kn0=math.degrees(math.atan2(KN[0]-HIP[0],KN[1]-HIP[1]));TL=math.hypot(KN[0]-HIP[0],KN[1]-HIP[1])
P=[0,.14,.30,.42,.55,.68,.82,.92];T=[40,22,-6,-26,-20,14,52,54];S=[12,-8,-32,-52,-100,-92,-42,-2]
def at(v,p):
    from scipy.interpolate import CubicSpline
    return float(CubicSpline(P+[1],v+[v[0]],bc_type='periodic')(p%1))
def leg(p,hip,br):
    a,b=at(T,p),at(S,p);o=Image.new('RGBA',f1.size);ra=math.radians(a);k=(hip[0]+TL*.92*math.sin(ra),hip[1]+TL*.92*math.cos(ra))
    
    o.alpha_composite(move(big(sh),dx=k[0]-KN[0],dy=k[1]-KN[1],rot=-b,c=KN,br=br));o.alpha_composite(move(big(th),dx=hip[0]-HIP[0],dy=hip[1]-HIP[1],rot=kn0-a,c=HIP,br=br));return o
def frame(t):
    far=leg(t+.5,(166,316),.6);near=leg(t,(148,318),1);low=max(bottom(near),bottom(far));c2=math.cos(2*math.pi*t);b=math.cos(4*math.pi*(t-.16)) # b=1: body lowest, weight on the foot
    o=Image.new('RGBA',f1.size);
    lean=3+1.5*b
    o.alpha_composite(far);o.alpha_composite(move(big(farm),rot=lean-26*c2+4,c=FS,dy=2*b,dx=2));o.alpha_composite(near)
    def fl(X,Y):
        th=math.radians(lean);u,v=X-150,(Y-310)/(1-.025*b);x=150+math.cos(th)*u+math.sin(th)*v;y=310-math.sin(th)*u+math.cos(th)*v
        hair=sm((75-y)/60);el=sm((172-x)/60)*sm((150-y)/40)*sm((y-60)/12);er=sm((x-285)/30)*sm((150-y)/30);hd=sm((205-y)/50);w=math.sin(4*math.pi*t-1.2)
        return x+hair*6*w, y+el*9*w+er*7*w-hd*2.5*b
    o.alpha_composite(warp(big(upper),fl));o.alpha_composite(move(big(arm),dx=6+1.5*b,dy=1+2*b,rot=lean+30*c2-8,c=SH))
    air=9*max(0,-b);return move(o,dy=G-low-air)
N=8
def fin(t): return frame(t)
F=[fin(i/N) for i in range(N)]
if __name__=='__main__': show(F,'/tmp/claude-0/s/467028420261/scratchpad/art/gb',h=400,ms=65)
