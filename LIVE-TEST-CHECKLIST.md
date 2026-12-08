# Live test checklist — owner, 2 devices (BV18 live page). Status: LIVE TEST PENDING
Each step: ✅ / ❌ + one line on what you saw. ~10 min. Both devices on the live page, footer shows BV18.
## Rooms (A = host, B = guest)
1. A: 👥 Battle a Friend — Online → ➕ Create Room → a 5-letter code shows, "Waiting for your friend to join…".
2. B: Join with a code → enter A's code → ⚔️ Join Room & Battle → both enter the same match within ~5 s.
3. Play 1 min: cards both sides appear, towers match on both screens (no desync), emotes arrive.
4. Finish the match → both see the same result → Back to Lobby works.
5. A: create a room, then Cancel room → B can no longer join that code.
6. 🔎 Open rooms: A hosts; B sees it in "Looking for open rooms…" and joins.
## Friends
7. After step 4, B → 👫 Friends → Recent opponents shows A → ➕ Friend. Do the same on A.
8. Both on the menu: each sees the other online within ~30 s. Close A's tab → B sees A offline within ~75 s.
9. B → Challenge A → A gets the challenge → accept → match starts (private room, not in Open rooms).
10. 🌐 Vs Friends — all time shows the head-to-head count after the match.
## Bug report (relay)
11. After any match → report → Send. "Report sent ✓" = relay delivered. If the email app opens instead, the relay is still down (FormSubmit returned 521 on 2026-12-08); the report stays in the on-device outbox and retries every 2 min.
Container status: rooms/friends tested with a stand-in broker only (proxy blocks WebSocket). Outbox stand-in test 11:33 UTC: kept after a 521 and a reload, cleared on success.
