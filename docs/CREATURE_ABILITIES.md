# Creature abilities and armorless combat

> December 9, 2026 · Proposed design experiment, not implemented or finalized. The current numerical armor, damage triangle and sequential counterattack rules in the [GDD](../README.md) remain the baseline until an alternative is tested and approved.

## Design goals

- Return to the original design intent: intact directional arrows are the universal creature durability resource and determine movement, attack, capture and survival.
- Experiment with one arrow broken per successful hit instead of universal numerical armor. Preserve meaningful combat-style distinctions through arrow-selection rules; the old damage triangle has no direct role without armor and needs reevaluation.
- Address first-strike dominance without making large creatures tedious to kill. Expensive creatures must justify their AP and capacity costs and reduced army activation count; cheap creatures should remain useful without being universally optimal.
- Differentiate creatures through meaningful tactical abilities, not numerous minor stat modifiers. Start with zero or one ability for most creatures and at most two for expensive creatures as a provisional design guideline. No need to assign every available ability to the initial seven-creature roster.
- Keep the current combat and capture rules independently configurable for controlled playtests. Do not rebalance Shaman powers or RP prices against an unselected combat model.

## Candidate ability pool

| Ability | Proposed effect | Decisions still open |
| --- | --- | --- |
| Armor X | Absorb the first X incoming hits instead of breaking an arrow. The Cave Bear could have Armor 1 and the Jötunn Armor 2. | Whether armor can be restored, interactions with Cleave and multi-target attacks, simultaneous resolution and RP awards. Treat as consumable protection rather than resetting numerical armor. |
| Reach X | Extend base attack range by X tiles along usable arrows (Reach 1 gives range 2). | Occupied-tile blocking, counterattack range, maximum X and ranged arrow priority. No extended capture or movement. |
| Whirlwind | Attack all enemies within legal attack reach in one activation; alternative variant also hits allies. | Friendly fire versus enemy-only, target snapshot, AP cost, arrow selection and multiple counters. |
| Canto X | Move up to X additional tiles after an attack or capture. | Recommended starting candidate: normal AP per step and usable movement arrows required; separate post-action allowance, exact rotation/undo/exhaustion rules TBD. |
| Jump | Jump over a creature in a straight line onto an empty tile, potentially enabling attacks from behind. | Arrow requirement, AP and movement cost, ally/enemy eligibility and landing restrictions. |
| Pack Tactics | If the attacking Spirit Wolf has a usable arrow pointing at an allied creature, the attacked enemy cannot counterattack. | Proposed initial interpretation: adjacent ally in a cardinal direction, any allied creature rather than only wolves; exhausted allies qualify. Check at combat initiation. |
| Retaliation | Candidate earlier design: resolve a legal counterattack before the incoming attack. | Reconsider under simultaneous damage resolution; it would require a distinct preemptive effect to remain meaningful. |
| Cleave | Break up to two arrows with a successful attack. | Arrow selection order, Armor interaction, excess breaks and cost. |
| Ambush | Compulsory automatic attack on an enemy entering the ambusher's legal attack range, including Reach; candidate limit once per turn. Baiting with a cheap or armored creature is intentional counterplay. | Reset timing, AP/exhaustion, counters, interrupted movement, visibility and undo remain open. This replaces the earlier counter-suppression concept; Pack Tactics retains that role. |
| Regeneration | Restore a broken arrow under a defined condition. | Trigger, frequency, targeting and limits TBD. |

A friendly-fire Whirlwind can intentionally sacrifice an exhausted or damaged ally, free capacity and allow a replacement to be summoned under the normal AP/ownership/exhaustion rules. It must not generate RP for damaging or killing allies. Preserve ordinary friendly dismissal; Whirlwind's tactical benefit is combining sacrifice with enemy damage in one attack. Do not finalize friendly fire or make sacrifice a requirement yet.

## Provisional roster illustration

These assignments are candidates, not final costs or approved kits. Spirit Wolf Pack Tactics is the newest explicit design direction and supersedes Canto as its initial candidate ability. Canto remains available in the pool; no second wolf ability is assumed.

| Creature | Existing cost | Candidate ability | Role |
| --- | ---: | --- | --- |
| Wisp | 1 | None | Cheap scout, expansion and support |
| Raven | 2 | Jump | Mobile flanker |
| Forest Sprite | 3 | Reach 1 | Ranged control |
| Spirit Wolf | 4 | Pack Tactics | Coordinated attacker, ally positioning |
| Draugr | 5 | Retaliation (reconsider) | Defensive fighter |
| Cave Bear | 6 | Armor 1 | Frontline brawler |
| Jötunn | 9 | Armor 2 and Whirlwind | Expensive area-control centerpiece |

The Jötunn occupies 90% of normal capacity and has the same four-arrow layout as the cheaper, faster Cave Bear. Armor 2 and Whirlwind are candidates for making its single activation meaningful, not guarantees of balance. Test cost efficiency, army activation count, recruitment rates, board control and swarm-versus-elite matchups. Keep creature pricing and roles open.

## Combat resolution experiment: simultaneous damage

The existing baseline resolves the initiating hit, applies any arrow break or kill, then checks whether the defender survives with a usable return arrow. This can deny the defender a counter solely because the attacker acts first. The proposed alternative, inspired by simultaneous combat damage in Magic: The Gathering, is to decide attack and legal counterattack before applying either result.

Proposed transaction:

1. Validate and commit the initiating attack under the current AP, arrow and range rules. Snapshot participating creatures, usable arrows, positions and relevant ability states.
2. Determine whether the defender can counterattack from that snapshot, including the return arrow and any range requirement, regardless of exhaustion. Pack Tactics can suppress this otherwise legal counter. A defender without a legal return direction still does not counter.
3. Determine both attack and counter outcomes (including any arrow choices and ability modifiers) without mutating either creature's arrow state.
4. Apply the outcomes together: consume applicable Armor charges in armorless mode, break arrows, remove creatures that lose their last intact arrow, update capacity, then award any legal RP and finish the activation. For a numerical-armor comparison, calculate both damage outcomes from the pre-exchange state and apply the ordinary armor/reset rules together. No counter-counterattack.

A defender can therefore return a hit even when the initial attack would destroy its return arrow or kill it. Mutual kills are possible. The attack and counter remain part of one committed combat exchange; the counter is not a new paid activation and still respects existing return-arrow legality. Pack Tactics makes supported wolves an explicit exception rather than a general first-strike advantage.

Test simultaneous resolution independently with numerical armor and with armorless combat. It may reduce initiative bias but can also deter attacks by fragile creatures; do not assume it alone solves first-turn advantage. Retaliation, Whirlwind with multiple defenders, controller targeting order, simultaneous last-creature elimination/draw handling, RP award/lockout and exact modifier ordering need explicit tests and decisions before implementation.

## Optional match mode: fog of war

Proposed optional game setting, not a default rule. Neutral and enemy-owned tiles are hidden unless adjacent to one of the player's creatures. This gives low-cost mobile creatures such as Wisps a meaningful scouting role without requiring a dedicated ability.

Visibility and undo design decisions (December 9, 2026):
- Own territory and own creatures remain visible; a creature reveals its own tile and the four cardinally adjacent tiles independent of intact arrow orientation or damage. This independence is agreed; cardinal adjacency is the initial candidate. Neutral/enemy tile ownership and occupants are concealed outside this visibility area. The board grid itself is always visible.
- Recompute visibility during movement, including provisional movement, as well as summoning, removal and relevant changes. In fog-of-war mode, undo may restore position but does not refund AP spent on the undone movement; scouting and retreating are allowed at that cost. Normal undo refunds remain unchanged with fog of war disabled. Exact rotation refund and movement allowance handling remain open.
- Open decisions: diagonal visibility, whether previously explored tiles retain last-known ownership or become completely hidden again, enemy visibility on owned tiles, information revealed by long-range attacks, hidden blockers, scoreboard information, and how Ambush interrupts provisional movement and interacts with undo. Do not allow undo to erase a resolved enemy reaction without an explicit rule.
- AI and player clients should use the same permitted information; presentation masking alone is insufficient for multiplayer. Authoritative rules still validate hidden occupancy and avoid revealing it through illegal-command feedback beyond the intended rules.

Keep fog of war off during core balance tests. Test it separately after base combat and territory rules stabilize.

## Suggested controlled playtests

Keep spells and special creature abilities disabled for the initial comparison of sequential vs simultaneous resolution under both numerical armor and armorless combat. Then enable small ability sets one at a time, including Pack Tactics and consumable Armor, and compare to the baseline. Use the provisional 4 vs. 6 wider deployment standard (see GDD §3), retaining equal and other asymmetric starting territory as controls, with identical AP/capacity for both players. Compare territorial and aggressive policies, first-player win rate, attack frequency, mutual kills, capacity exchange, creature selection, VP and RP. Fog of war is a separate optional-mode experiment. Revisit Shaman kits only after choosing the combat model.

## Sequential versus simultaneous armorless combat: heuristic results (December 9, 2026)

1,800 executed independent Python matches, 300 matched seeds per configuration, both aggressive policies, per-tile capture, no numerical armor, no abilities, no Shaman powers or fog of war. The sequential runs reproduced the earlier aggressive-layout results. Simultaneous eligibility is evaluated before arrow destruction; AI forecasts account for the new counter rule.

| Layout | Sequential P1/P2/draw | Simultaneous P1/P2/draw | Mean VP margin (P1 minus P2), sequential → simultaneous |
| --- | --- | --- | --- |
| Symmetric | 274/23/3 | 222/75/3 | 39.84 → 23.62 |
| Wider P2 deployment | 242/54/4 | 201/98/1 | 24.06 → 12.89 |
| Forward P2 deployment | 237/60/3 | 220/77/3 | 21.96 → 19.16 |

Wider simultaneous deployment produced 35.65 initiated attacks and 6.39 counters per match, versus 40.56 and 4.33 sequentially. Simultaneous combat reduces initiative bias without solving it (67% first-player wins even in the best tested layout). Test consumable Armor and other abilities separately; these results are heuristic, not Spark balance verification. The AI favors cheap recruitment, omits dismissal and uses a shallow action evaluation. No baseline gameplay change is approved.

## Initial ability ablation: 4 vs. 6 wider deployment

December 9, 2026: 6,750 completed independent heuristic matches (five configurations × nine ordered AI policy pairings × 150 matched seeds), armorless simultaneous combat, per-tile capture, no spells or other abilities. Armor charges persist until consumed; Cave Bear has Armor 1, Jötunn Armor 2. Wolf Pack Tactics suppresses otherwise legal counters when a usable arrow points at an adjacent ally. Armor absorption awards no RP in this test. The first four configurations use unchanged recruitment scoring; the fifth adds illustrative recruitment bonuses for Wolf (+0.15), Bear (+0.22), and Jötunn (+0.44), not calibrated creature values. No timeouts; no-ability controls reproduce previous 4v6 win counts.

| Configuration | P1 wins /150 territorial | Balanced | Aggressive | Aggressive attacks/match | Aggressive kills/match |
| --- | ---: | ---: | ---: | ---: | ---: |
| Baseline | 57 | 65 | 74 | 29.49 | 16.68 |
| Armor only | 58 | 63 | 65 | 27.73 | 15.84 |
| Pack Tactics only | 57 | 65 | 76 | 29.35 | 16.45 |
| Both | 58 | 63 | 67 | 27.91 | 15.88 |
| Both + recruitment sensitivity | 79 | 75 | 95 | 19.11 | 9.09 |

In the aggressive mirror, both abilities without recruitment bonuses absorbed 90 hits and prevented 80 legal counters across 150 matches. Jötunn was never recruited in the first four configurations. With recruitment bonuses, 35 Jötnar appeared in the aggressive mirror and 27 in each of the balanced and territorial mirrors. This is a heuristic sensitivity, not evidence that the Jötunn is balanced; other creatures still lack abilities and the heuristic does not plan formations or assess long-term defensive value. The bonus scenario shifts aggressive first-player wins to 95/150 and reduces combat substantially. Aggressive AI continues to struggle against territory-oriented AI. Keep 4v6 as the working standard, not final balance. Next candidates: Reach, Jump and Whirlwind, separately before combining. No gameplay implementation or stat approval.
