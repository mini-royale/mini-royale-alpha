from puppet import *
f=pad(clean(nowhite(cell('speargobs',1),(208,140,238,176)),5,3000));G=453;W0=332;H=520
big=lambda im:im
upper=big(poly(f,[(60,100),(110,45),(230,45),(290,85),(290,130),(236,164),(240,178),(262,182),(262,210),(242,222),(246,262),(262,300),(258,328),(244,340),(214,345),(196,338),(190,318),(168,322),(163,336),(150,330),(150,262),(146,232),(141,214),(136,196),(118,170),(60,130)]))
spear=big(poly(f,[(0,0),(20,0),(62,120),(98,186),(110,205),(118,210),(140,190),(150,232),(120,250),(166,362),(150,374),(100,268),(66,262),(64,205),(76,196),(0,80)]));SP=(140,215)
fre=big(poly(f,[(232,180),(262,176),(300,186),(330,215),(332,290),(280,290),(278,232),(262,222),(236,220)]));FR=(244,200)
F=big(poly(f,[(164,318),(190,315),(206,322),(208,352),(198,368),(204,386),(192,410),(180,414),(172,458),(150,458),(110,415),(110,380),(148,380),(152,362),(166,354)]));HF=(196,316)
K=big(poly(f,[(214,320),(250,330),(270,334),(312,336),(320,390),(312,424),(280,420),(278,392),(250,392),(222,384),(204,366),(206,345)]));HK=(222,322)
ST=[('F',4,0),('F',-20,0),('F',-42,0),('F',-60,2),('K',-8,14),('K',26,22),('K',54,20),('F',20,12)]
def leg(i,hip,br):
    k,r,l=ST[i%8];im,h=(F,HF) if k=='F' else (K,HK);return move(im,dx=hip[0]-h[0],dy=hip[1]-h[1]-l*.4,rot=r,c=h,br=br)
def frame(i):
    t=i/8;c2=math.cos(2*math.pi*t);b=math.cos(4*math.pi*(t-.16));lean=-3-1.5*b
    far=leg(i+4,(212,314),.62);near=leg(i,(200,314),1);low=max(bottom(far),bottom(near));o=Image.new('RGBA',f.size);w=math.sin(4*math.pi*t-1.2)
    o.alpha_composite(far);o.alpha_composite(move(spear,dx=-5*c2-1,dy=3*b,rot=lean+6*c2,c=SP));o.alpha_composite(near)
    def fl(X,Y):
        th=math.radians(lean);u,v=X-205,(Y-320)/(1-.025*b);x=205+math.cos(th)*u+math.sin(th)*v;y=320-math.sin(th)*u+math.cos(th)*v
        el=sm((118-x)/30)*sm((165-y)/20);er=sm((x-205)/50)*sm((158-y)/30);return x,y+el*7*w+er*8*w
    o.alpha_composite(warp(upper,fl));o.alpha_composite(move(fre,dx=-2,dy=2*b,rot=lean-24*c2+6,c=FR))
    return move(o,dy=G-low-8*max(0,-b))
F8=[frame(i) for i in range(8)]
if __name__=='__main__': show(F8,'/tmp/claude-0/s/467028420261/scratchpad/art/sg',h=400,ms=65)
