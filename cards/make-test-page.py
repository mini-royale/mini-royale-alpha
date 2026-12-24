"""Owner's private test page = the build + a version label and a report button that copies, because this page cannot send. Test page only, never the game.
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
function mrReportSend(reportBtnEl, opts){ /* test page: nothing can be sent from here, so the report is copied instead */
  opts = opts || {}; var b = $(opts.sendId === "pauseReportContinueBtn" || opts.sendId === "pauseReportQuitBtn" ? "copyMatchP" : "copyMatchE"), p = $(opts.panelId || "reportPanel"); if(p) p.style.display = "none"; if(b){ mrCopyMatch(b); setTimeout(function(){ if(/Copied/.test(b.textContent)) b.textContent = "✅ Copied. Sending to Muse only works in the real game"; }, 300); }
}
function mrReportSendReal(reportBtnEl, opts){""" % (num, commit))
open(out, "w", encoding="utf8").write(h); print("test page", num, commit, len(h.encode()))
