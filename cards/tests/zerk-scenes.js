// The Berserker page. Add, change or remove a line, then: node zerk-film.js <folder> <id>, node zerk-scene-stats.js per build, python3 ../make-clips-page.py
// [section, id, title, what to watch, drops, options]. drops: [seconds, side, card, x, y]; P = the owner, E = the opponent; slow cards (P.E.K.K.A 2.4 s to land) need an early drop
// a time of -1 = the moment the first troop has landed (landing times differ between versions)
// options: set:"H" (the big-slap versions instead of the usual six), foe:1 (she is the opponent's), rage:1 (starts at half health), cy (middle of the picture), secs
const Z = (t, x, y) => [t, "P", "berserker", x, y], e = (t, k, x, y) => [t, "E", k, x, y], p = (t, k, x, y) => [t, "P", k, x, y], L = 118, R = 422;
module.exports = [
 ["The heavies", "hv1", "Golem at your bridge", "Average of 12 drops, from her first slap until he dies. Live: 79 px forward. Muse's idea: 27 px forward. First Live: 67 px back. Perfect: 70 px forward.", [[0,"E","golem",R,440], [-1,"P","berserker",R,560]], { cy:460, secs:10 }],
 ["The heavies", "hv2", "Giant at your bridge", "Average of 12 drops, from her first slap until he dies. Live: 56 px forward. Muse's idea: 29 px forward. First Live: 49 px back. Perfect: 49 px forward.", [[0,"E","giant",R,440], [-1,"P","berserker",R,560]], { cy:460, secs:7 }],
 ["The heavies", "hv3", "P.E.K.K.A at your bridge", "Average of 12 drops, from her first slap until he dies. Live: 5 px forward. Muse's idea: 62 px back. First Live: 88 px back. Perfect: holds his spot.", [[0,"E","pekka",R,440], [-1,"P","berserker",R,560]], { cy:460, secs:10 }],
 ["The heavies", "hv4", "Royal Giant at your bridge", "Average of 12 drops, from her first slap until he dies. Live: 12 px forward. Muse's idea: 23 px back. First Live: 57 px back. Perfect: 11 px forward.", [[0,"E","royalgiant",R,440], [-1,"P","berserker",R,560]], { cy:460, secs:7 }],
 ["The heavies", "hv5", "Giant Skeleton at your bridge", "Average of 12 drops, from her first slap until he dies. Live: 4 px back. Muse's idea: 88 px back. First Live: 100 px back. Perfect: 15 px back.", [[0,"E","giantskel",R,440], [-1,"P","berserker",R,560]], { cy:460, secs:7 }],
 ["Knight", "kn1", "Knight on the lane, then the tower", "", [Z(0,L,520), e(0,"knight",L,300)], { secs:9 }],
 ["Knight", "kn2", "The other way: she chases your Knight", "", [[0,"E","berserker",R,300], p(0,"knight",R,520)], { foe:1, cy:500, secs:9 }],
 ["Knight", "kn3", "Knight pulls her to the middle", "", [Z(0,L,520), e(1,"knight",235,300)], { secs:9 }],
 ["Knight", "kn4", "Knight dropped beside her at the tower", "", [Z(0,R,470), e(3,"knight",340,285)], { secs:9 }],
 ["Knight", "kn5", "She defends your tower from a Knight", "", [e(0,"knight",L,430), Z(.8,150,560)], { cy:330, secs:9 }],
 ["Valkyrie", "va1", "Valkyrie on the lane", "", [Z(0,R,520), e(0,"valkyrie",R,300)], { secs:8 }],
 ["Valkyrie", "va2", "Valkyrie pulls her to the middle", "", [Z(0,L,520), e(1,"valkyrie",235,300)], { secs:9 }],
 ["Valkyrie", "va3", "Valkyrie dropped high, near the King Tower", "", [Z(0,L,520), e(1.6,"valkyrie",205,225)], { secs:9 }],
 ["Valkyrie", "va4", "She defends your tower from a Valkyrie", "", [e(0,"valkyrie",R,430), Z(.8,390,560)], { cy:330, secs:9 }],
 ["Giant", "gi1", "Giant: she lands dead center in front of him", "", [e(0,"giant",L,420), e(0,"musketeer",L,350), Z(1.2,L,505)], { cy:330, secs:10 }],
 ["Giant", "gi2", "The same Giant: she lands barely off-center", "", [e(0,"giant",L,420), e(0,"musketeer",L,350), Z(1.2,L+12,505)], { cy:330, secs:10 }],
 ["Giant", "gi3", "Giant with a Musketeer behind him", "", [e(0,"giant",L,430), e(0,"musketeer",L,340), Z(1,150,570)], { cy:330, secs:10 }],
 ["Giant", "gi4", "She walks with your own Giant", "", [p(0,"giant",R,440), Z(.6,R,530), e(2.6,"knight",370,290)], { secs:10 }],
 ["Giant Skeleton", "gs1", "Giant Skeleton on the lane", "", [Z(0,L,520), e(0,"giantskel",L,300)], { secs:9 }],
 ["Giant Skeleton", "gs2", "Giant Skeleton pulls her to the middle", "", [Z(0,R,520), e(.3,"giantskel",320,320)], { secs:9 }],
 ["Giant Skeleton", "gs3", "Giant Skeleton walks up while she hits the tower", "", [Z(0,L,480), e(2.4,"giantskel",185,285)], { secs:9 }],
 ["Giant Skeleton", "gs4", "She defends your tower from him", "", [e(0,"giantskel",R,430), Z(.8,390,570)], { cy:330, secs:9 }],
 ["Golem", "go1", "Golem deep on your side, then you push behind her", "", [e(0,"golem",L,500), Z(1.2,140,610), p(5,"musketeer",L,660)], { cy:490, secs:11 }],
 ["Golem", "go3", "Golem on their side as she attacks", "", [e(0,"golem",L,300), Z(1.4,L,520)], { secs:15 }],
 ["Golem", "go4", "She runs behind your own Golem", "", [p(0,"golem",R,400), Z(2.5,R,520), e(4,"knight",R,250)], { secs:11 }],
 ["Others", "ot1", "Mini P.E.K.K.A in the middle", "", [Z(0,R,520), e(1,"minipekka",310,300)], { secs:8 }],
 ["Others", "ot2", "P.E.K.K.A placed up front to stop her", "", [Z(0,L,640), e(1,"pekka",L+24,350)], { secs:11 }],
 ["Others", "ot5", "P.E.K.K.A placed too close to the tower", "", [Z(0,L,640), e(1,"pekka",L+24,190)], { secs:12 }],
 ["Others", "ot3", "Prince on the lane", "", [Z(0,L,520), e(0,"prince",L,290)], { secs:8 }],
 ["Others", "ot4", "Barbarians in the middle", "", [Z(0,L,520), e(0.8,"barbarians",236,295)], { secs:8 }],
].map(a => ({ group:a[0], id:a[1], title:a[2], look:a[3], drops:a[4], ...(a[5] || {}) }));
