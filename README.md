# Image to Three.js miner

Generates a Three.js module for a prompt image through the competition witness: drafts, selection, rewrites against
renders and a final pick, within the per-prompt budget. Every module is centered on the origin and scaled uniformly to
fit the unit cube.

Entry point: `main.py` -> `async generate(image, seed, witness) -> str | None`. The plan is `ACTIVE_PLAN` in
`miner404/versions.py`.

## Live run

```sh
uv venv --python 3.13 .venv-live
uv pip install --python .venv-live/bin/python -r requirements.txt
git clone --branch miner-runtime-v0.1.5 --depth 1 https://github.com/404-Repo/404-gen-subnet.git ../404-sdk
```

Create `witness.json` next to `main.py`, with `witness_url` set to `https://witness.subnet404.xyz` and
`proof_parameters` set to the absolute path of `404-sdk/witness-server/verifier/params`. Then:

```sh
.venv-live/bin/python main.py --prompts prompts.txt --seed PUBLISHED_SEED --wallet-name NAME --wallet-hotkey HOTKEY
```

## Credits

The pipeline is a fork of [TiltGilt/VertexLoom](https://github.com/TiltGilt/VertexLoom) at 2385ec1, itself built on
taohunter251/lark-ridge, SmoothTight/newvictor, Rabbit692/sedge-hollow and research-somthing-t/lumen-kit.

A budget reserve setting is adapted from the public round-5 submissions taohunter251/knot-stack and
bottleneck-earbud/plover-gate.

`miner404/patch.py` and the SEARCH/REPLACE edit format come from kaito0311/3d-gen-sub (MIT License, see `NOTICE.md`).

The step schedule (one lineage, gpt-6-astra on steps 2, 5 and 7, a detail line on the late steps) follows the public
round-7 submission Olauge-Secret/whimbrel-carr-dub; it is reimplemented here, no file of it is copied. The two-candidate
steps and the Terra gate are our own.

The photo detail zooms (`images.detail_zooms`, `prompts.zooms_line`) are ported from the public round-8 submission
every523Thing/linnet73.

## Changes from forge3d-4@646cfce6
- **One lineage, eight judged steps** (`versions.py`): the merged best draft is rewritten through eight steps, each rewrite
  kept only if the gate prefers it. Step 1 runs on Sol xhigh.
- **Two candidates on the Sol steps 1, 3, 4, 6 and 8**: two rewrites of the same module (on step 1 one with the materials
  focus, one with the shape focus); each is gated against the parent, and the passing child with the largest gate gap is
  kept. When the rest of the chain would not fit the budget, `fit_rest` drops second candidates from the last step back.
- **Step gate on gpt-6.1-terra medium** (`pipeline.GATE_MODEL`), keeping a child when its mean penalty gap is at least -0.4
  (`GATE_DRAW`): the same two judge questions (left view parent first, right view child first) at ~40% of a Sol gate's credits.
- **Detail line on steps 3-8** (`prompts.DETAIL_NUDGE`, `Step.nudge`): each of these rewrites first compares the photo with
  the current model for small visible details the model omits or renders too simply, adds or sharpens the most noticeable,
  and leaves shape, proportions, pose and colours alone.
- **Photo detail zooms on the Sol rewrites of steps 3-8** (`Step.zooms`): the photo's two most detailed areas (lettering,
  seams, ribs, rims, small parts; ranked by oriented edge strength inside the object, integer arithmetic so every machine
  picks the same areas) are enlarged and sent ahead of the current module's views, with a line saying where each lies on
  the object. Worked out once per prompt; if it fails, the rewrite goes out without them.
- **gpt-6-astra high on steps 2, 5 and 7** (Sol xhigh as fallback), Sol max on step 6. The budget planner (`fit_rest`) moves
  Astra steps to Sol xhigh, the last one first, whenever the rest of the chain would not fit; this comes before dropping any
  second candidate or lowering any effort.
- **Gate notes on every step** (`info=('gate',)`), `keep_dark=True` (a part that looks dark in the grid is not lightened),
  draft critique on Sol high.
- **Budget**: `SAFETY` 0.03; no credits held back for an end stage; step gate on Terra medium / 4,096 output tokens. Each call
  is admitted against its full worst case, a call the budget guard refuses is skipped instead of failing the prompt, and an
  unusable provider reply is counted as a spent call at its worst case.
- **`miner404/powsafe.py`**: `-x ** 2` (a SyntaxError in JavaScript) is rewritten as `-(x ** 2)` before the module is
  rendered and stored. Only parentheses are added, only outside strings and comments, and only where the sign is unary.
- **No pipeline rotation**: the stand-up pose and the yaw search are removed. Any turn of the object is written by the model.
- **Uniform scale only**: a module whose main group is scaled unevenly is sent back for repair (then made uniform), and the
  final module is made uniform.

In the code but switched off (one line each): a named-defect patch step (add `'named'` to its `info`), a
rejected-change note (`REJECTED_KEPT`), a shrink guard (`SHRINK_FLOOR`), a rejection-streak cap (`STREAK_CAP`).

The pipeline writes no geometry, pose, scale, colour, material or light itself: every change acts on what the model is
asked to write or on which of the model's modules is kept. Models: gpt-6.1-sol, gpt-6-astra and gpt-6.1-terra (all on `pricing.json`).
