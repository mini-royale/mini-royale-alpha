// The Berserker page. Add, change or remove a line, then: node zerk-film.js <folder> <id>, node zerk-scene-stats.js per build, python3 ../make-clips-page.py
// [section, id, title, what to watch, drops, options]. drops: [seconds, side, card, x, y]; P = the owner, E = the opponent; slow cards (P.E.K.K.A 2.4 s to land) need an early drop
// options: set:"H" (the big-slap versions instead of the usual six), foe:1 (she is the opponent's), rage:1 (starts at half health), cy (middle of the picture), secs
const Z = (t, x, y) => [t, "P", "berserker", x, y], e = (t, k, x, y) => [t, "E", k, x, y], p = (t, k, x, y) => [t, "P", k, x, y], L = 118, R = 422;
module.exports = [
 ["Giants", "g1", "Giant Skeleton, head on", "Watch if his swings reach her, and where his bomb drops.", [Z(0,L,520), e(0,"giantskel",L,300)]],
 ["Giants", "g2", "Giant Skeleton in the middle", "He pulls her off the lane.", [Z(0,R,520), e(.3,"giantskel",320,320)]],
 ["Giants", "g3", "Giant Skeleton while she hits the tower", "He walks up next to her.", [Z(0,L,480), e(2.4,"giantskel",185,285)]],
 ["Giants", "g4", "Giant walking at your tower", "You drop her to stop him.", [e(0,"giant",L,330), Z(1.2,L,540)], { cy:430 }],
 ["Giants", "g5", "Giant with a Musketeer behind him", "She has to get through him to the shooter.", [e(0,"giant",L,390), e(0,"musketeer",L,310), Z(.8,190,520)], { cy:500 }],
 ["Giants", "g6", "Your own Giant in front of her", "They answer with Barbarians.", [p(0,"giant",L,440), Z(0,L,520), e(1.8,"barbarians",170,290)]],
 ["Giants", "g7", "P.E.K.K.A at the bridge", "The heaviest fighter, landed and waiting.", [Z(.9,L,520), e(0,"pekka",200,330)]],
 ["One against one", "c1", "Knight, going up", "She chases him, then goes for the tower.", [Z(0,L,520), e(0,"knight",L,300)]],
 ["One against one", "c2", "Knight, coming down at you", "The other direction and the other lane.", [[0,"E","berserker",R,300], p(0,"knight",R,520)], { foe:1, cy:500 }],
 ["One against one", "c3", "Valkyrie", "Does her spin still land?", [Z(0,L,520), e(0,"valkyrie",L,300)]],
 ["One against one", "c6", "Prince", "His charge against her push.", [Z(0,R,520), e(0,"prince",R,290)]],
 ["One against one", "c7", "Mini P.E.K.K.A", "Does his big hit land?", [Z(0,L,520), e(0,"minipekka",L,300)]],
 ["One against one", "m1", "Berserker against Berserker", "Same version on both sides.", [Z(0,L,520), e(0,"berserker",L,300)]],
 ["One against one", "c8", "Alone against the tower", "Nobody defends.", [Z(0,L,520)]],
 ["Pulled and lured", "k1", "Knight in the middle", "The simple pull.", [Z(0,L,520), e(1,"knight",235,300)]],
 ["Pulled and lured", "k7", "Barbarians in the middle", "Five at once around her.", [Z(0,L,520), e(.8,"barbarians",240,295)]],
 ["Pulled and lured", "d1", "Skeletons, then a Knight further over", "Two pulls, all the way across.", [Z(0,L,520), e(1,"skeletons",225,320), e(1.5,"knight",270,315)]],
 ["Pulled and lured", "d6", "Left, right, left", "Baits on both sides so she keeps turning.", [Z(0,L,520), e(1,"skeletons",225,320), e(1.7,"goblins",325,310), e(2.8,"knight",215,290), e(5,"goblins",330,300)]],
 ["Pulled and lured", "d3", "Pulled off the tower", "She is already hitting it when a Knight lands beside her.", [Z(0,L,470), e(3.2,"knight",200,290)]],
 ["Pulled and lured", "u5", "Lured to the top, step by step", "Goblins, a Knight higher up, then Skeletons by the King Tower.", [Z(0,L,520), e(1,"goblins",220,310), e(1.8,"knight",265,235), e(4.2,"skeletons",300,170)]],
 ["Buildings and busy fights", "o1", "Cannon in the middle", "Buildings can't be pushed.", [Z(0,L,520), e(.8,"cannon",240,310)]],
 ["Buildings and busy fights", "o2", "Tombstone in the middle", "Skeletons keep coming.", [Z(0,L,520), e(.5,"tombstone",235,315)]],
 ["Buildings and busy fights", "p3", "Your Musketeer behind her", "Skeleton Army drops on both.", [Z(0,L,500), p(0,"musketeer",L,560), e(1.6,"skelarmy",150,320)]],
 ["Buildings and busy fights", "p4", "A Hog runs past her", "She meets him on the bridge.", [Z(0,L,540), e(0,"hog",L,300)], { cy:420 }],
 ["The big slap", "b1", "Big slap on a Knight", "Only the big slap changes between Muse's three.", [Z(0,L,520), e(.6,"knight",L,300)], { set:"H" }],
 ["The big slap", "b3", "Big slap on a Giant Skeleton", "The same on a heavy one.", [Z(0,R,520), e(.3,"giantskel",320,320)], { set:"H" }],
].map(a => ({ group:a[0], id:a[1], title:a[2], look:a[3], drops:a[4], ...(a[5] || {}) }));
