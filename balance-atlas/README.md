# Runes of Nyaggdrasil — Shaman Balance Atlas

The standalone website lives at `../docs/index.html`. Enable GitHub Pages from the main branch, /docs folder. No runtime dependencies or backend.

## Update the atlas

Edit `data.json` with current-kit results, then run `python3 balance-atlas/build.py` from the repository root. Commit both the source data and regenerated HTML. The template is in `template.html`. No new simulations are implied by these website updates.

## Current dataset (2026-12-12)

280 actual primary matches: 232 competitive and 48 Stormweaver-vs-generic. Bloodcaller/Farseer use approved 4/4 RP single-spell scenario 2 (16 seeds, both seats); Stormweaver uses selected S9 (12 seeds, both seats); Fatebinder uses selected R6 (Foreordained + Norn's Binding 6 RP, six seeds, both seats, three opponents, both modes). Only 72 R6 primary games are included for Fatebinder; no other passive or price variants or no-passive baselines are pooled. Reversed-color audits and superseded kits/costs are excluded. Untested mirror matchups remain blank. The original experiment archives and source CSV/JSONL files are retained in the project conversation; the normalized per-match dataset is included here. Farseer's passive remains pending; tiers have not been assigned.

Each record includes mode, seed, starting color, player kits, result (1 = P1 win, 0 = P2 win, .5 = draw, null = unresolved), source, duration, action/combat counts, spell casts, RP expenditure, and Ragnarök flag. Preserve source references and both player orders. Do not pool incompatible kit revisions or double-count rotational audit games. Tiers are not assigned yet.
