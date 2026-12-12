# DECISIONS — one line per hourly review: time | suggested | decision | why
12-12 10:03 | - | START E2 ga9 | 4 GA lines plateaued on ~55 params; add 96 zero-init hidden-bias genes, one line
12-12 10:14 | - | STAGED ROLLOUT | owner: stage 1 manual review +1h (11:15), stage 2 longer (~3h), then try recurring task; hourly task disabled until then; on failure analyse, never blind retry
