"""Owner's private test page = the build + a version label + a "Copy this match" button. Test page only, never the game.
python3 cards/make-test-page.py <build.html> <out.html> <test number> <commit>"""
import sys, re
src, out, num, commit = sys.argv[1:5]; h = open(src, encoding="utf8").read()
def rep(a, b):
    global h
    assert h.count(a) == 1, (h.count(a), a[:80]); h = h.replace(a, b)
t = re.search(r"<title>[^<]*</title>", h).group(0)
rep(t, '<title>Mini Royale test: new cards</title><meta name="claude:search" content="A playable test build of a browser card-battle game with two lanes, towers, elixir and a deck builder. The player builds a deck, drags cards onto the arena and fights a bot. Bright cartoon style, made for phones.">')
rep('fb.textContent = "BV" + BUILD_VER;', 'fb.textContent = "TEST %s · %s";' % (num, commit))
end = h.rindex("</body>")
h = h[:end] + """<script>
(function(){ /* test page only: copy a match as text so it can be replayed */
  var VER = "TEST %s %s", last = null;
  function pack(){ if(!S || !S.inputLog || !S.inputLog.length) return last; var lv = null; try{ lv = botLevel; }catch(e){} return last = JSON.stringify({ v:VER, seed:S.seed, tick:S.tick, over:!!S.over, hash:typeof stateHash === "function" ? stateHash() : null, mode:mode, diff:difficulty, level:lv, deckP:(S.handP.concat(S.queueP)).sort(), my:myDeck, bot:S.enemyDeck, man:!!S.botManual, in:S.inputLog.map(function(i){ return [i.tick, i.side, i.hand, i.x, i.y]; }) }); }
  function make(old, id){ if(!old || document.getElementById(id)) return; old.style.setProperty("display", "none", "important"); /* the mail report cannot open from this page */ var b = document.createElement("button"); b.type = "button"; b.id = id; b.className = "btn ghost"; b.style.cssText = "margin-top:8px;font-size:.85rem;padding:8px 12px"; b.textContent = "📋 Copy this match (to report a bug)"; old.after(b);
    b.addEventListener("click", function(){ var t = pack(); if(!t){ b.textContent = "Nothing to copy yet: play a card first"; return; } var ok = function(){ b.textContent = "✅ Copied. Paste it in the chat"; setTimeout(function(){ b.textContent = "📋 Copy this match (to report a bug)"; }, 4000); }, box = function(){ var a = document.getElementById(id + "T"); if(!a){ a = document.createElement("textarea"); a.id = id + "T"; a.readOnly = true; a.style.cssText = "width:100%%;height:70px;margin-top:6px;font-size:11px;box-sizing:border-box"; b.after(a); } a.value = t; a.focus(); a.select(); a.setSelectionRange(0, t.length); var y = false; try{ y = document.execCommand("copy"); }catch(e){} if(y) ok(); else b.textContent = "Press and hold the box, then Copy"; };
      if(navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(ok, box); else box(); }); }
  make(document.getElementById("%s"), "copyMatchP"); make(document.getElementById("reportBtn"), "copyMatchE");
})();
</script>
""" % (num, commit, "pauseReportBtn") + h[end:]
open(out, "w", encoding="utf8").write(h); print("test page", num, commit, len(h.encode()))
