# split_stat.py <dir> <bot>: that bot's share per foe, by the deck type it holds, and mirror / cross
import json,glob,math,sys,collections as c
R=[json.loads(l) for f in glob.glob(sys.argv[1]+'/d.?') for l in open(f) if l.strip()];b=sys.argv[2]
def st(R):
    p=c.defaultdict(list)
    for r in R: p[r['seed']].append(1 if r['winner']==('P' if r['a']==b else 'E') else .5 if not r['winner'] else 0)
    v=[sum(x)/len(x) for x in p.values()];n=len(v)
    if n<8: return '-'
    m=sum(v)/n;return '%.3f+-%.3f/%d'%(m,1.96*math.sqrt(sum((x-m)**2 for x in v))/n,len(R))
G={'tank':{'golem','giant','royalgiant','pekka'},'hog':{'hog'},'balloon':{'balloon'},'siege':{'xbow','mortar'},'miner':{'miner'},'bait':{'gobbarrel','princess'}}
for foe in sorted({r['a'] if r['b']==b else r['b'] for r in R if b in(r['a'],r['b'])}):
    w=[r for r in R if {r['a'],r['b']}=={b,foe}];me=lambda r:set(r['deckP' if r['a']==b else 'deckE'])
    print(b,'vs',foe,'all',st(w),'mirror',st([r for r in w if r['deckP']==r['deckE']]),'cross',st([r for r in w if r['deckP']!=r['deckE']]),'| holding',' '.join(g+' '+st([r for r in w if s&me(r)]) for g,s in G.items()),'none of these',st([r for r in w if not set().union(*G.values())&me(r)]))
