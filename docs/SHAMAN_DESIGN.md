# Shaman Design Drafts

> December 9, 2026 · Eight provisional kits. The [GDD §12](../README.md#12-shamans-rune-points-and-spells) defines the agreed shared RP and casting rules. This file preserves the current brainstorming roster, not balanced or implemented powers. All names, numerical values, costs, targeting and unresolved mechanics remain subject to approval/testing.

## Design principles

- Each Shaman has one minor spell, one major spell and optionally a passive. Titles rather than personal names; Norse-inspired identity. All share the core creature roster.
- Individually priced spells, not universal costs. The major price is the RP cap; minor casts retain unspent RP. Immediate RP from initiated combat, counterattack multiplier and Rune Fatigue configurable including zero, one cast per turn, RP lockout through the opponent's turn. See GDD for precise rules.
- Spells should be sufficiently strong to motivate fighting, reward fighting and enable more fighting. Prefer manipulating existing mechanics to direct spell damage or extra resource systems. No Sami-style capture specialist; do not promote territory rushing.
- Temporary effects normally end at the end of the opponent's following turn. Explicit exceptions for offensive-only/current-turn effects; healing and restoration persist. No reactive casting.

## Provisional base spell prices

December 9, 2026: initial playtest candidates, not final balance. These are base RP costs before Rune Fatigue. The base major price is also the initial RP cap; current prices and cap follow the GDD fatigue formula.

| Shaman | Minor (RP) | Major (RP) |
| --- | ---: | ---: |
| The Lifekeeper | 2 | 8 |
| The Bloodcaller | 4 | 12 |
| The Stormweaver | 3 | 8 |
| The Fatebinder | 3 | 7 |
| The Farseer | 3 | 10 |
| The Unbound | 4 | 10 |
| The Gilded Jarl | 3 | 8 |
| The Runewarden | 3 | 9 |

Test these with the provisional additive RP coefficients 0.10 per actual armor damage, 0.50 per arrow break, and 1.00 per kill, each multiplied by the target's base cost. Start comparisons with counterattack multiplier 0 and Rune Fatigue 0; include a separate fatigue-rate 0.20 trial. Both remain configurable. The prices are hypotheses pending reproducible rules-engine benchmarks, not empirically established balance.

For an undamaged target defeated entirely through initiated attacks, uncapped gross RP is base cost × (0.10 × max armor × original arrow count + 0.50 × original arrow count + 1.00). Examples: Wisp 1.7 RP, Raven 4.8, Forest Sprite 7.8, Spirit Wolf 14.8, Draugr 20, Cave Bear 30, Jötunn 55.8. Actual awards depend on damage inflicted by the attacker, current cap, spell lockout and any modifiers. This illustrates why expensive durable targets may generate disproportionately large rewards.

## Eight draft kits

### The Lifekeeper — restoration and attrition

Andy-inspired; preserve living creatures rather than replace them.

- Passive: TBD; none is a valid initial choice.
- Minor: Heal one friendly creature for X armor. Consider a fixed amount versus an amount tied to RP paid; prefer a defined spell price initially, with the variable-payment option unresolved.
- Major: Heal all friendly creatures and/or restore X broken arrows (e.g. one per living creature). Exact combination, amount and restored-arrow selection TBD.
- Healing caps at max armor; restoring an arrow returns an original destroyed direction, not a new direction or resurrection. Arrow restoration has much greater strategic value than armor healing.

### The Bloodcaller — Berserker specialization

- Passive: Berserkers deal X additional armor damage.
- Minor: Berserkers gain movement allowance and additional damage.
- Major: Each initiated Berserker attack guarantees one arrow break regardless of armor. Proposed: retain seeded random arrow selection, at most one break per hit, normal armor reset; exclude counterattacks initially.
- Tune carefully against large creatures and the RP reward structure. Exact bonuses, applicability and duration TBD.

### The Stormweaver — Tactician specialization and weather

Olaf-inspired; restrict enemy positioning.

- Passive: TBD; candidate Tactician damage bonus or one free rotation per activation.
- Minor — Blizzard: Reduce enemy creature movement allowance by X during the opponent's next turn (candidate X = 1).
- Major — Wintersturm: Reduce enemy movement and disable rotation until the end of the opponent's following turn.
- Proposed movement floor is zero (e.g. a Jötunn at movement 1 becomes stationary under a -1 effect). Existing legal attacks, captures and counterattacks remain possible. Do not add the earlier proposed Tactician damage bonus to Wintersturm without approval. Exact reduction and whether newly summoned/refreshed creatures inherit weather restrictions TBD.

### The Fatebinder — Controller specialization and disabling arrows

- Passive: TBD; candidate additional Controller armor damage.
- Minor: Disable one chosen intact arrow of one enemy creature.
- Major: Stun one enemy creature, disabling all intact arrows and rotation.
- Both effects last through the opponent's following turn. Disabled arrows cannot provide movement, capture, attack or counterattack; they still count for survival and can be broken. Stun does not itself cause damage, arrow loss or death. Full-army Stun rejected: a single creature can represent a large portion of an army.
- Partial disable allows other intact directions and normal rotation unless explicitly prohibited; disabled direction follows the creature's body-relative arrow (proposed implementation interpretation). Dismiss/Wait while stunned remains open; do not silently choose a rule.

### The Farseer — indirect combat and Reach

Grit-inspired; engage safely from range.

- Passive: TBD; none possible.
- Minor: One friendly creature gains Reach (+1 tile attack range) until the end of the caster's turn.
- Major: All friendly creatures gain Reach for one turn; exact expiry (own turn end vs default opponent turn end) TBD.
- Reach extends attack range along usable cardinal arrows, not movement or capture. Counterattacks require their own legal range and return direction (proposed); intervening occupied tiles/line of sight and arrow selection direction at range remain open. Do not assume attacks pass through creatures.

### The Unbound — matchup manipulation

- Passive: Outgoing combat ignores advantage and disadvantage, giving neutral base damage (2 instead of 1/2/4). Incoming matchup remains normal (proposed); arrows still break according to the attacking creature's actual combat style.
- Minor: One friendly creature gains advantage against all combat styles.
- Major: All friendly creatures gain advantage against all combat styles.
- Spell overrides the passive for affected creatures. Exact duration and whether counterattacks benefit follow the normal duration rules unless explicitly changed; balance TBD.

### The Gilded Jarl — larger army, costly actions

- Passive: Increased total capacity by X, increased AP costs by Y, capture limited to one tile per activation.
- Minor: One friendly creature regains normal capture ability for one turn.
- Major: One friendly creature regains normal capture ability permanently until killed/dismissed.
- This is an army-size specialist with capture as a drawback, not a capture-acceleration specialist. Normal capture still uses the active ruleset's AP costs, eligible arrow directions and occupation restrictions.
- Original proposal increases costs broadly; recommended experiment starts with summoning AP only, rather than taxing movement/rotation. Scope, X/Y, one-tile selection rule, permanent effect stacking and exact duration TBD. Keep RP target weighting tied to base creature cost for comparability.

### The Runewarden — offensive defense

- Passive: Friendly creatures take reduced armor damage (candidate floor 1).
- Minor: Protect one friendly creature from its next arrow break; effect expiry and armor resolution when triggered TBD.
- Major — Shield Wall: Friendly creatures receive substantially reduced damage from enemy counterattacks, encouraging initiated engagements. This replaces the earlier counterattack-first proposal, which discouraged combat.
- Exact values, minimum damage under Shield Wall, stacking with passive, and minor shielding behavior TBD.

## Terminology

| Term | Meaning |
| --- | --- |
| Shaman | Off-board commander (not Summoner). |
| Creature | Summoned battlefield entity. |
| Passive | Optional inherent Shaman ability. |
| Minor Spell / Major Spell | The two RP-funded active abilities. |
| Heal | Recover lost armor; use healing, not repair. |
| Restore | Recover a destroyed original arrow. |
| Damage | Reduce current armor. |
| Break | Destroy an intact arrow. |
| Kill | Break the last intact arrow, removing the creature. |
| Disable | Temporarily suppress an intact arrow's functions without breaking it. |
| Stun | Disable all arrows and rotation. |
| Reach | Increase attack range, not movement or capture range. |
| Shield | Protect against a specified damaging effect. |
| Refresh | Remove exhaustion; movement allowance restoration is separate. |
| Rune Points (RP) | Combat-earned spell resource. |
| Rune Fatigue | Cumulative proportional spell-price/cap escalation after casting, configurable including zero. |
| Action Points (AP) | Per-turn action budget, separate from RP. |
| Victory Points (VP) | Cumulative territory score. |

## Open decisions before kit implementation

Validate or tune the provisional base minor/major prices; finalize each passive, target/area, effect magnitude, duration, modifier order, stacking, rounding, and edge cases before implementing that kit. Do not treat an example number or candidate mechanic as a final rule. Keep title-based visual identities provisional. No capture-specialist kit.

Test baseline RP acquisition under the capture-per-tile experiment separately from Shaman passives/spells. Tune RP rates, fatigue and counterattack multiplier independently; benchmark cast frequency and timing, offensive engagement, first/second-player balance, and win rates by kit/roster. Use the same authoritative MatchRules commands for AI and human. Avoid spells producing direct RP, avoid rewarding receiving damage, and retain the lockout through the opponent's turn.

### Durability versus territory opportunity cost

Design concern: an activation spent on a nonlethal attack forfeits the chance to capture tiles and earn recurring VP, even when the attack weakens the enemy. High armor combined with multiple arrows and full armor resets may make fights too slow relative to the 100 VP score race. RP-funded spells are intended to reward combat, but should not be the only reason combat is strategically worthwhile. After isolated capture-cost and RP experiments, measure hits/activations to first break and kill, AP and VP opportunity cost, remaining scoring turns, combat and capture frequency, RP/major access, and win rates. Test creature armor/durability adjustments separately if needed; no stat changes approved yet. Do not treat illustrative match projections as verified benchmark results.
