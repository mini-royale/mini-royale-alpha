"""Owner's private test page = the build + a version label and a report button that saves to the page's private storage (needs the db capability declared), because the relay to Muse cannot be reached from here. Test page only, never the game.
python3 cards/make-test-page.py <build.html> <out.html> <test number> <commit>"""
import sys, re
src, out, num, commit = sys.argv[1:5]; h = open(src, encoding="utf8").read()
def rep(a, b):
    global h
    assert h.count(a) == 1, (h.count(a), a[:80]); h = h.replace(a, b)
t = re.search(r"<title>[^<]*</title>", h).group(0)
rep(t, '<title>Mini Royale test: new cards</title><meta name="claude:search" content="A playable test build of a browser card-battle game with two lanes, towers, elixir and a deck builder. The player builds a deck, drags cards onto the arena and fights a bot. Bright cartoon style, made for phones.">')
rep('fb.textContent = "BV" + BUILD_VER;', 'fb.textContent = "TEST %s · %s";' % (num, commit))
rep("function mrReportSend(reportBtnEl, opts){", """window.MR_BUILD_TAG = "TEST %s %s";
function mrReportSend(btn, opts){ /* test page: the relay to Muse is not reachable from here, so the report is saved in the page's own private storage (collection "reports"); Claude reads it there and passes it on to Muse. No storage = the match text is copied instead */
  opts = opts || {}; var n = $(opts.noteId || "reportNote"), p = $(opts.panelId || "reportPanel"), text = mrMatchText(), name = btn ? btn.textContent : ""; if(p) p.style.display = "none";
  if(!text){ if(btn) btn.textContent = "Nothing to send yet: play a card first"; return; }
  var id = "r" + Date.now().toString(36) + Math.random().toString(36).slice(2, 6), rep = { type:opts.type || __reportType, note:n ? n.value.trim() : "", build:window.MR_BUILD_TAG, at:new Date().toISOString(), match:text, status:"new" }, over = false;
  var say = function(t2, back){ if(btn){ btn.disabled = false; btn.textContent = t2; if(back) setTimeout(function(){ if(btn.textContent === t2) btn.textContent = name; }, 5000); } };
  var fail = function(){ if(over) return; over = true; say("Could not send. Use Copy this match", true); var b = $(opts.panelId === "pauseReportPanel" ? "copyMatchP" : "copyMatchE"); if(b) mrCopyMatch(b); };
  if(btn){ btn.disabled = true; btn.textContent = "Sending…"; } var tm = setTimeout(fail, 12000);
  try{ if(!window.claude || !window.claude.use) throw 0; window.claude.use("db").then(function(db){ if(!db) throw 0; return db.doc("reports/" + id).set(rep); }).then(function(){ clearTimeout(tm); if(!over){ over = true; if(n) n.value = ""; say("✅ Sent for Muse", true); } }).catch(function(){ clearTimeout(tm); fail(); }); }catch(e){ clearTimeout(tm); fail(); }
}
/* third choice beside Bug and Suggestion: a match the bots should learn from */
[["reportSugBtn", "reportTrnBtn", function(){ reportSetType("Training game"); }], ["pauseReportSugBtn", "pauseReportTrnBtn", function(){ __midReportType = "Training game"; mrMidReportPaint(); }]].forEach(function(q){ var o = $(q[0]); if(!o || $(q[1])) return; var b = o.cloneNode(false); b.id = q[1]; b.textContent = "Training game"; o.parentNode.appendChild(b); o.parentNode.style.flexWrap = "wrap"; b.addEventListener("click", q[2]); });
setInterval(function(){ [["reportTrnBtn", __reportType], ["pauseReportTrnBtn", typeof __midReportType === "undefined" ? "" : __midReportType]].forEach(function(q){ var b = $(q[0]); if(!b) return; var on = q[1] === "Training game"; b.style.opacity = on ? "1" : ".55"; b.style.borderColor = on ? "var(--gold)" : ""; }); }, 200);
function mrReportSendReal(reportBtnEl, opts){""" % (num, commit))
rep('type="button" style="width:auto;padding:4px 10px;font-size:.8rem;font-weight:700;opacity:.85">Bug or suggestion.</button>', 'type="button" style="width:auto;padding:4px 10px;font-size:.8rem;font-weight:700;opacity:.85">📨 Share with Muse</button>')
h = h.replace('rpBtn.textContent = "Bug or suggestion.";', 'rpBtn.textContent = "📨 Share with Muse";')
open(out, "w", encoding="utf8").write(h); print("test page", num, commit, len(h.encode()))
