// The comparison: same start, same opponent, same camera, only the Berserker's version changes. Read by comparison.js (text and numbers) and film-comparison.js (videos).
// drops: [seconds, side, card, x, y]; P = blue (bottom), E = red (top); -1 = when the first one has landed. film:1 = there is a video. see = what the owner's spec wants to see
const L = 118, R = 422, bridge = (k, name, see, secs) => ({ id:"br-" + k, film:1, card:k, group:"On the bridge", title:name, see, drops:[[0, "E", k, R, 390], [-1, "P", "berserker", R, 456]], secs, cx:R, cy:k === "golem" ? 385 : 345, wide:k === "golem" ? 270 : 236 });
module.exports = [
  bridge("knight", "Knight", "Chased and bounced, not glued and deleted.", 4),
  bridge("valkyrie", "Valkyrie", "Chased and bounced, and the Valkyrie hits back.", 4),
  bridge("giantskel", "Giant Skeleton", "Pushed back some, not way back, and he hits her.", 7),
  bridge("giant", "Giant", "Barely pushed.", 6),
  bridge("pekka", "P.E.K.K.A", "Pushed a little, keeps swinging, and beats the Berserker.", 7),
  bridge("golem", "Baby Golem (proxy for Golem)", "Barely pushed at all.", 10),
  { id:"mid-giantskel", film:1, card:"giantskel", group:"In a match", title:"Giant Skeleton dropped toward the middle while she hits the tower", see:"A good answer: pushed back some, his bomb and the tower matter.", drops:[[0, "P", "berserker", L, 480], [2.4, "E", "giantskel", 185, 285]], secs:12, cx:180, cy:320, wide:320 },
  { id:"top-knight", film:1, card:"knight", group:"In a match", title:"Knight dropped up top to defend", see:"Tough enough to buy time.", drops:[[0, "P", "berserker", L, 520], [1.6, "E", "knight", 205, 225]], secs:9, cx:180, cy:320, wide:320 },
  { id:"push-golem", film:1, card:"golem", group:"In a match", title:"Baby Golem with a Mini P.E.K.K.A behind, she stands in the way", see:"He is barely pushed, so the push can build behind him.", drops:[[0, "E", "golem", R, 330], [1, "E", "minipekka", R, 262], [2, "P", "berserker", R, 540]], secs:12, cx:370, cy:400, wide:320 },
  { id:"mid-barbarians", film:1, card:"barbarians", group:"In a match", title:"Barbarians in the middle", see:"Light troops fly and get chased, but not across the arena.", drops:[[0, "P", "berserker", L, 520], [.8, "E", "barbarians", 236, 295]], secs:8, cx:180, cy:320, wide:320 },
  { id:"top-valkyrie", card:"valkyrie", group:"Text only", title:"Valkyrie dropped up top to defend", see:"Tough enough to buy time.", drops:[[0, "P", "berserker", L, 520], [1.6, "E", "valkyrie", 205, 225]], secs:9 },
  { id:"def-golem", card:"golem", group:"Text only", title:"Baby Golem dropped on their side as she attacks", see:"The other direction: she does not carry him to the tower.", drops:[[0, "E", "golem", L, 300], [1.4, "P", "berserker", L, 520]], secs:15 },
  { id:"push-giant", card:"giant", group:"Text only", title:"Giant with a Musketeer behind, she stands in the way", see:"Barely pushed, the push can build.", drops:[[0, "E", "giant", R, 330], [1, "E", "musketeer", R, 262], [2, "P", "berserker", R, 540]], secs:12 },
  { id:"def-giant", card:"giant", group:"Text only", title:"Giant dropped on their side as she attacks", see:"The other direction.", drops:[[0, "E", "giant", L, 300], [1.4, "P", "berserker", L, 520]], secs:12 },
  { id:"front-pekka", card:"pekka", group:"Text only", title:"P.E.K.K.A placed up front to stop her", see:"Still a good answer: P.E.K.K.A kills the Berserker.", drops:[[0, "P", "berserker", L, 645], [1, "E", "pekka", L + 24, 350]], secs:12 },
  { id:"br-archers", card:"archers", group:"Text only", title:"Archers on the bridge", see:"They fly, but not across the arena.", drops:[[0, "E", "archers", R, 390], [-1, "P", "berserker", R, 456]], secs:4 }
];
