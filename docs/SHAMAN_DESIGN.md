# Shaman designs — v0.4 playtest

> December 10, 2026: the eight armorless Shaman adaptations used in the full simulation are accepted as the initial human-playtest kits, not final balance or implemented features. [GDD §12](../README.md#12-shamans-rune-points-and-spells) defines shared casting rules. The earlier numerical-armor drafts remain available in Git history (blob d37ac9684aacb658889017b948e24ed8d11727ed) for baseline comparison.

## Shared rules and starting prices

All Shamans share the seven-creature roster, have one minor and one major spell, and may have a passive. Titles rather than personal names. No capture-specialist kit. Territory wins matches; fighting earns spells that should encourage more meaningful fighting.

| Shaman | Minor RP | Major RP / initial cap |
| --- | ---: | ---: |
| Lifekeeper | 2 | 8 |
| Bloodcaller | 4 | 12 |
| Stormweaver | 3 | 8 |
| Fatebinder | 3 | 7 |
| Farseer | 3 | 10 |
| Unbound | 4 | 10 |
| Gilded Jarl | 3 | 8 |
| Runewarden | 3 | 9 |

Default playtest: RP reward = target base cost × (0.50 × actual arrows broken + 1.00 × kills), additive including the last arrow and kill. No RP for absorbed Armor hits, friendly casualties, receiving damage, spell effects, or Ambush reactions in the reference simulation. Counterattack RP multiplier defaults to 0; configurable including zero. RP cap equals current major cost. Fatigue defaults to 20%, linear: base price × (1 + prior casts × 0.20); both costs and cap increase after either cast. Keep fatigue, counterattack multiplier and reward coefficients configurable. No change to lockout, one cast per own turn, immediate RP, minor remainder or major full drain. A cast costs no AP. Fractional RP supported.

Uncapped gross RP for destroying a fresh creature solely through initiating hits: Wisp 1.5, Raven 4, Forest Sprite 6, Spirit Wolf 10, Draugr 12.5, Cave Bear 18, Jötunn 27. Absorbed hits yield nothing. Restored arrows can be broken again for RP if otherwise eligible.

## Eight initial kits

The following effects reproduce the simulation's intended rules, including its provisional magnitude/duration choices. Human-target selection uses legal player choices rather than the AI's automatic selection heuristic. Effects normally expire at the end of the opponent's following turn unless specified.

### Lifekeeper — restoration and attrition

- Passive: none.
- Minor (2): restore one destroyed original arrow on one living friendly creature, or restore one spent native Armor charge if applicable. Reference AI prioritizes missing arrows, then depleted native Armor.
- Major (8): restore one destroyed original arrow on each living friendly creature and refill its native Armor charges to the native maximum, without removing existing extra charges.
- Restoration is permanent until the arrow/charge is lost again; no resurrection or new arrow directions. Choose a valid original arrow; the simulation used the first missing body-relative arrow. Whether major selection is manual per creature or fixed is open.

### Bloodcaller — Berserker specialization

- Passive: Berserker creatures gain +1 movement allowance.
- Minor (4): Berserkers gain another +1 movement allowance and Cleave (up to two arrow breaks per unblocked initiated attack).
- Major (12): Berserker initiated attacks break up to two arrows and bypass Armor; bypass does not consume its charges. No extra movement beyond passive.
- Both active buffs end at the caster's turn end; Cleave/piercing apply to voluntary initiating attacks, not counters or Ambush reactions. A normal Armor charge absorbs the entire minor Cleave hit. Random selection remains seeded, without replacement; no excess breaks beyond intact arrows.

### Stormweaver — weather and movement control

- Passive: none for now (unresolved).
- Minor (3), Blizzard: enemy movement allowance −1 on the opponent's next turn, minimum 0.
- Major (8), Wintersturm: same −1 movement and prevent enemy rotation through the end of that turn.
- Restrictions apply to the enemy army, including new creatures if relevant. Existing legal attacks, captures and counters remain possible.

### Fatebinder — disabling arrows

- Passive: none for now (unresolved).
- Minor (3): disable one chosen intact arrow on one enemy.
- Major (7): Stun one enemy, disabling all its intact arrows and rotation.
- Both persist through enemy next turn. Disabled arrows retain survival value and may be destroyed; the disabled arrow follows body-relative direction when rotated. No direct damage, no full-army stun. Dismissal/Wait remain subject to ordinary legality; verify stunned creature edge cases.

### Farseer — indirect combat

- Passive: none.
- Minor (3): one ally gains Reach +1.
- Major (10): all allies gain Reach +1.
- Both expire at the caster's turn end; bonuses stack with native Reach (Forest Sprite range 3). Only attack/counterattack range changes, not movement or capture; intervening occupants block line of attack.

### Unbound — arrow-selection mastery

- Passive: all outgoing hits, including counters, use deterministic priority: target arrow facing the damage source first, then clockwise.
- Minor (4): one ally gains Controller-style choice of arrow to destroy.
- Major (10): all allies gain Controller-style choice.
- Both last through the end of the opponent's following turn, overriding the passive only for affected creatures. This replaces the obsolete damage-matchup manipulation; native style otherwise still identifies creatures for applicable effects.

### Gilded Jarl — larger army, costly summoning

- Passive: 12 total capacity instead of 10; summoning costs +1 AP per creature, capacity cost unchanged; each Capture action can change at most one eligible tile.
- Minor (3): one ally regains normal capture for the caster's current turn.
- Major (8): one ally permanently regains normal capture until killed or dismissed.
- The single-tile restriction is an intentional drawback, not a territory acceleration specialization. Choose one legal tile when restricted. Normal capture pays 1 AP per changed tile; RP weighting uses the target's original base cost. The simulation used heuristic tile choice.

### Runewarden — offensive defense

- Passive: every summoned friendly creature starts with one extra consumable Armor charge, stacking with native Armor.
- Minor (3): give one ally one additional consumable Armor charge; persists until spent.
- Major (9), Shield Wall: ignore damage from enemy counterattacks through the end of the opponent's following turn. A legal counter is still resolved, but breaks no arrows and consumes no Armor. Does not protect against voluntary attacks or Ambush's initiating reaction.
- No automatic armor recharge. Native and granted charges stack in the reference test; restoration by Lifekeeper is limited to native armor as above.

## Full-system exploratory simulation (December 10)

2,704 matches, 16 seeds per ordered case, 4v6 wider, simultaneous armorless combat, per-tile capture, all assigned creature abilities, 20% fatigue, 0 counter RP, ability-aware recruitment. 144 no-Shaman controls reproduced prior scores/winners. 9,597 spells cast; all spells exercised. Heuristic independent of Spark; not a definitive balance ranking.

| Shaman | Balanced win % | Aggressive win % |
| --- | ---: | ---: |
| Lifekeeper | 52.2 | 67.0 |
| Bloodcaller | 50.9 | 57.6 |
| Stormweaver | 51.8 | 48.7 |
| Fatebinder | 55.8 | 63.8 |
| Farseer | 50.0 | 53.1 |
| Unbound | 45.5 | 62.1 |
| Gilded Jarl | 10.3 | 29.0 |
| Runewarden | 63.4 | 17.4 |

224 non-mirror matches per Shaman per policy, including both turn orders; draws count in denominator. Primary outliers to investigate separately: Gilded Jarl (capture penalty), Runewarden (large playstyle disparity). Do not rebalance before human tests. Others also remain provisional, particularly Lifekeeper/Fatebinder under aggressive play.

Mirror first-player wins: balanced 46/128, aggressive 61/128. Spells per match (both players): balanced 1.73, aggressive 6.20; majors 0.31 and 1.23 respectively. Balanced attacks increased from 3.94 to 5.35 per match; aggressive heuristic still struggles against territory-focused opponents. RP accounting, fatigue and lockout were exercised, but zero-fatigue comparison remains open. AI bonuses are not creature stat changes.

## Implementation and balance checklist

- Preserve the common RP rules and verify every spell's targeting, duration, effect ordering, disabled vs destroyed arrows, Armor/Cleave/Reach interactions, exhaustion, mutual kills and capacity release. Invalid/cancelled targeting must not spend RP.
- Keep unresolved passives absent, not silently invent them. Use legal human targeting and seeded deterministic AI/replay choices; exact targeting UI, restoration selection, fixed precision and edge cases should be documented.
- Maintain separate baseline configurations for numerical armor and the former kits; do not mix their 1/2/4 damage system with the new defaults. Baseline armor reward included 0.10 × actual armor damage; this term is inactive in v0.4.
- Measure attack/capture opportunity cost, cast timing and frequency, RP waste, first-player balance, creature recruitment and VP margin. Adjust outliers separately after human feedback. No final balance is implied.

## Vocabulary

Heal is numerical armor recovery in the historical rules only; Restore returns a destroyed original arrow; Armor is consumable hit protection; Break destroys an intact arrow; Kill destroys the last arrow; Disable temporarily removes arrow functionality while preserving survival; Stun disables all arrows and rotation; Reach extends attack range; Refresh removes exhaustion, not necessarily movement spent; Shield protects against specified damage. RP funds spells, AP funds actions, VP determines score.
