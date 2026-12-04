"""One lineage, eight judged steps: two candidates on the Sol steps 1, 3, 4, 6 and 8 (each gated against the parent; the
passing child with the largest gate gap is kept), gpt-6-astra on steps 2, 5 and 7, a detail line on steps 3-8, gate notes on
every step, the photo's two most detailed areas enlarged on the Sol rewrites of steps 3-8 (from the public round-8
submission every523Thing/linnet73), keep_dark; SAFETY 0.03, no credits held back for an end stage, step gate on gpt-6.1-terra medium at -0.4. When the
budget is short, fit_rest moves Astra steps to Sol first, then drops second candidates from the last step back. The
named-defect patch (add 'named' to a step's info) and the rejected-change note (pipeline.REJECTED_KEPT) are in the code but
switched off."""
from .pipeline import Draft, StagePlan, Step
from .prompts import DETAIL_NUDGE

SOL_X = (('gpt-6.1-sol', 'xhigh'),)
ASTRA = (('gpt-6-astra', 'high'),)
HIGH = ('gpt-6.1-sol', 'high')
XHIGH = ('gpt-6.1-sol', 'xhigh')

ACTIVE_PLAN = StagePlan(
    drafts=(
        Draft(start='plain', model='gpt-6.1-sol', effort='high'),
        Draft(start='proportions', model='gpt-6.1-sol', effort='high'),
        Draft(start='plain', model='gpt-6.1-sol', effort='high'),
        Draft(start='proportions', model='gpt-6.1-sol', effort='high'),
        Draft(start='plain', model='gpt-6.1-sol', effort='high'),
        Draft(start='proportions', model='gpt-6.1-sol', effort='high'),
    ),
    steps=(  # two candidates (best gate gap kept) on the Sol steps 1, 3, 4, 6, 8
        # the detail line and the photo detail zooms on steps 3-8
        Step(rewrites=SOL_X * 2, focus=('materials', 'shape'), fallback=HIGH, info=('gate',)),
        Step(rewrites=ASTRA, focus=('materials', 'shape'), fallback=XHIGH, info=('gate',)),
        Step(rewrites=SOL_X * 2, fallback=HIGH, info=('gate',), nudge=DETAIL_NUDGE, zooms=True),
        Step(rewrites=SOL_X * 2, fallback=HIGH, info=('gate',), nudge=DETAIL_NUDGE, zooms=True),
        Step(rewrites=ASTRA, fallback=XHIGH, info=('gate',), nudge=DETAIL_NUDGE, zooms=True),
        Step(rewrites=(('gpt-6.1-sol', 'max'),) * 2, fallback=XHIGH, info=('gate',), nudge=DETAIL_NUDGE, zooms=True),
        Step(rewrites=ASTRA, fallback=XHIGH, info=('gate',), nudge=DETAIL_NUDGE, zooms=True),
        Step(rewrites=SOL_X * 2, fallback=HIGH, info=('gate',), nudge=DETAIL_NUDGE, zooms=True),
    ),
    draft_keep=1,
    fill=0.999,
    render_cap=76,
    keep_dark=True,
)
