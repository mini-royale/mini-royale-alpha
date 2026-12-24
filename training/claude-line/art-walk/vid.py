import os,json,subprocess,shutil;from PIL import Image,ImageDraw,ImageFont
A='/tmp/claude-0/s/467028420261/scratchpad/art/';V=A+'v/';shutil.rmtree(V,ignore_errors=True);os.makedirs(V);F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s);n=0
def put(a,b,t,rep):
    global n
    o=Image.new('RGB',(1080,680),(20,24,40));d=ImageDraw.Draw(o);d.text((540,40),t,fill='white',font=F(34),anchor='mm')
    for x,im,l in((15,a,'NOW'),(555,b,'NEW')): o.paste(im.resize((510,510),1),(x,130));d.text((x+255,100),l,fill=(255,210,90),font=F(32),anchor='mm')
    for _ in range(rep): o.save(V+f'{n:05d}.jpg',quality=92);n+=1
N={'icewizard':'Ice Wizard','goblins':'Goblin','speargobs':'Spear Goblin'}
for k in N:
    im=lambda D,i:Image.open(A+D+f'/{k}/{i:03d}.jpg')
    a,e=(100,250) if k=='icewizard' else (100,240) if k=='goblins' else (60,215)
    for i in range(a,e): put(im('Fb',i),im('Fa',i),N[k]+' (real speed)',1)
    for i in range(a,a+60 if k!='icewizard' else a+110): put(im('Fb',i),im('Fa',i),N[k]+' (slow motion)',4 if k!='icewizard' else 3)
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','60','-i',V+'%05d.jpg','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-movflags','+faststart',A+'walks-before-after.mp4'],check=True);print(n/60,'s')
