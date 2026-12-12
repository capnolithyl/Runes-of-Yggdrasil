# Runes of Nyaggdrasil — Shaman Balance Atlas

The standalone website lives at `../docs/index.html`. Enable GitHub Pages from the main branch, /docs folder. No runtime dependencies or backend.

## Update the atlas

Edit `data.json` with current-kit results, then run `python3 balance-atlas/build.py` from the repository root. Commit both the source data and regenerated HTML. The template is in `template.html`. No new simulations are implied by these website updates.

## Current dataset (2026-12-12)

216 actual primary matches: 168 competitive and 48 Stormweaver-vs-generic. All four current kits are provisionally selected. Stormweaver S9 contributes 96 current-kit matches (Bloodcaller and generic, 12 seeds); Fatebinder R6 contributes 48 (Bloodcaller and Stormweaver, six seeds); Farseer M1-4 contributes 72 (Bloodcaller, Stormweaver and Fatebinder, six seeds). Munin's Guidance allows one free 90° clockwise/counterclockwise rotation after surviving enemy-initiated combat; Huginn's Sight costs 4 RP. The 136 superseded no-passive Farseer records have been removed from current standings, not pooled. Original experiments remain in the project archives. Color audits and experimental variants excluded. Untested mirror matchups remain blank. Tiers have not been assigned.

Each record includes mode, seed, starting color, player kits, result (1 = P1 win, 0 = P2 win, .5 = draw, null = unresolved), source, duration, action/combat counts, spell casts, RP expenditure, and Ragnarök flag. Preserve source references and both player orders. Do not pool incompatible kit revisions or double-count rotational audit games. Tiers are not assigned yet.
