// The Berserker page. Add, change or remove a line, then: node zerk-film.js <folder> <id>, node zerk-scene-stats.js per build, python3 ../make-clips-page.py
// [section, id, title, what to watch, drops, options]. drops: [seconds, side, card, x, y]; P = the owner, E = the opponent; slow cards (P.E.K.K.A 2.4 s to land) need an early drop
// options: set:"H" (the big-slap versions instead of the usual six), foe:1 (she is the opponent's), rage:1 (starts at half health), cy (middle of the picture), secs
const Z = (t, x, y) => [t, "P", "berserker", x, y], e = (t, k, x, y) => [t, "E", k, x, y], p = (t, k, x, y) => [t, "P", k, x, y], L = 118, R = 422;
module.exports = [
 ["Berserker", "n1", "Knight: chase, then the tower", "", [Z(0,L,520), e(0,"knight",L,300)], { secs:9 }],
 ["Berserker", "n2", "The other way: she chases your Knight", "", [[0,"E","berserker",R,300], p(0,"knight",R,520)], { foe:1, cy:500, secs:9 }],
 ["Berserker", "n3", "Valkyrie", "", [Z(0,R,520), e(0,"valkyrie",R,300)], { secs:7 }],
 ["Berserker", "n4", "Giant Skeleton", "", [Z(0,L,520), e(0,"giantskel",L,300)], { secs:9 }],
 ["Berserker", "n5", "Golem on your side, then you push behind her", "", [e(0,"golem",L,500), Z(1.2,140,610), p(5,"musketeer",L,660)], { cy:490, secs:12 }],
 ["Berserker", "n6", "She runs behind your own Golem", "", [p(0,"golem",R,400), Z(2.5,R,520), e(4,"knight",R,250)], { secs:12 }],
 ["Berserker", "n7", "Mini P.E.K.K.A pulls her to the middle", "", [Z(0,R,520), e(1,"minipekka",310,300)], { secs:8 }],
 ["Berserker", "n8", "P.E.K.K.A at the bridge", "", [Z(.9,L,520), e(0,"pekka",200,330)], { secs:9 }],
].map(a => ({ group:a[0], id:a[1], title:a[2], look:a[3], drops:a[4], ...(a[5] || {}) }));
