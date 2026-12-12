# DECISIONS — one line per hourly review: time | suggested | decision | why
12-12 10:03 | - | START E2 ga9 | 4 GA lines plateaued on ~55 params; add 96 zero-init hidden-bias genes, one line
12-12 10:14 | - | STAGED ROLLOUT | owner: stage 1 manual review +1h (11:15), stage 2 longer (~3h), then try recurring task; hourly task disabled until then; on failure analyse, never blind retry
12-12 10:14 | - | SCALE RULE | owner: more chats only as results earn them. Add 1 worker session only after stages 1-2 are clean AND the running idea shows a new best (or a clear near-miss trend); one at a time, each reviewed before the next
12-12 10:23 | KEEP | KEEP | ga9-20 done 25 min, 2624 g, cand .604 vs standing .636 (gap -.032), CPU 4.4/4 saturated, saving ok; d2 genes present (ga9-20c3 carries d2, unmutated this gen by the 40% branch); too early to judge
