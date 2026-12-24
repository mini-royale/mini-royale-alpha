import re,base64
s=open('../aud/test.html').read();b=base64.b64encode(open('pekka7.webp','rb').read()).decode()
s,n=re.subn(r'(?<![a-z])pekka:\["data:image/webp;base64,[A-Za-z0-9+/=]+"',lambda m:'pekka:["data:image/webp;base64,'+b+'"',s);assert n==1,n
def r(a,c):
    global s;assert s.count(a)==1,(s.count(a),a);s=s.replace(a,c)
s,n=re.subn(r'(?<![a-z])pekka:\{n:5,kind:"troop"\}','pekka:{n:7,kind:"troop"}',s);assert n==1,n
r('  if(moved) return 1 + Math.floor(strideOf(u).n) % 2;','  if(moved && u.key==="pekka") return [1,5,2,6][Math.floor(strideOf(u).n*2) % 4]; /* step, pass, other step, pass */\n  if(moved) return 1 + Math.floor(strideOf(u).n) % 2;')
open('new.html','w').write(s)
