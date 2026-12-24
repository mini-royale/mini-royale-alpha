from PIL import Image,ImageDraw
import sys
m=Image.open('sheet3941233.webp').convert('RGBA');W=m.width/5
def cell(i):
    x=round(i*W);return m.crop((x,0,x+386,460))
if __name__=='__main__':
    o=Image.new('RGBA',(3*772,600),(90,170,90,255))
    for n,i in enumerate([1,3,4]):
        c=cell(i).crop((0,170,386,460)).resize((772,580),3);o.alpha_composite(c,(n*772,0))
    d=ImageDraw.Draw(o)
    for n in range(3):
        for x in range(0,386,50):d.line([(n*772+x*2,0),(n*772+x*2,580)],fill=(255,255,0,90));d.text((n*772+x*2+2,2),str(x),fill='white')
        for y in range(200,460,50):d.line([(n*772,(y-170)*2),(n*772+772,(y-170)*2)],fill=(255,255,0,90));d.text((n*772+2,(y-170)*2),str(y),fill='white')
    o.convert('RGB').save('zoom.png')
