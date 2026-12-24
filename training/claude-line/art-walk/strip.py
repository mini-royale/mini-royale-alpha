import json,sys;from PIL import Image,ImageDraw
A='/tmp/claude-0/s/467028420261/scratchpad/art/';D=sys.argv[1];o=Image.new('RGB',(200*9,200*9))
for r,k in enumerate(('icewizard','goblins','speargobs')):
    L=json.load(open(A+D+'/'+k+'/log.json'));a=next((i for i,x in enumerate(L) if x[0] in(3,4)),200);print(k,'attack from',a,'alive',sum(x[1] for x in L),''.join('%x'%x[0] for x in L))
    I=[80+3*i for i in range(9)]+[a-12+3*i for i in range(18)]
    for j,i in enumerate(I):
        t=Image.open(A+D+'/'+k+f'/{min(i,419):03d}.jpg').resize((200,200),1);ImageDraw.Draw(t).text((4,4),f'{i} p{L[min(i,419)][0]}',fill='white');o.paste(t,(j%9*200,(r*3+j//9)*200))
o.save(A+D+'.png')
