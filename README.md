# Runes of Yggdrasil

**A Norse-inspired turn-based tactics game about summoning creatures, breaking runic arrows, and capturing territory.**

> **Game design reference · v0.4 human-playtest specification · December 10, 2026**  
> This document describes the agreed gameplay and identifies provisional prototype rules and unresolved decisions. It is intended to be the gameplay source of truth for future development. Newer rules here override older brainstorming notes. The accepted v0.4 playtest profile is the implementation target, not a claim of completed Spark implementation or final balance. Preserve v0.3 as a regression configuration. Design influences include Tetra Master, Phantasy Star Online Episode III: C.A.R.D. Revolution, Advance Wars, Magic: The Gathering and D&D.

**Technical implementation:** [Unity 6 / URP development plan](docs/UNITY_TECH_STACK.md). This document is the source of truth for gameplay rules; the technical plan defines the traditional Unity engine, asset workflow, architecture, AI-assisted development, and mobile roadmap. The Unity Spark prototype follows the gameplay rules in this README and the platform-specific architecture in §18; older technical notes do not override these rules.

## 1. The core concept

Two rival **Shamans** conjure mythological creatures onto a grid battlefield. Every creature has **directional arrows** that simultaneously determine its **movement**, **attack directions**, **territory-capture reach**, and **survival**. In v0.4, each successful unblocked hit breaks one arrow; universal numerical armor is removed. Selected abilities provide consumable Armor charges or other tactical advantages. Losing an arrow permanently reduces a creature's capabilities until a spell or ability explicitly restores it. Losing the final arrow kills the creature.

Players spend a fixed **action-point (AP)** budget on summoning, movement, rotation, attacks and capture. The v0.4 Shaman system adds **Rune Points (RP)**, earned through offensive combat and spent on spells instead of AP. Each Shaman has limited total **creature capacity**, creating a choice between numerous smaller units and a few powerful ones. The primary win condition is **cumulative points from owned tiles**. Total elimination is an additional immediate defeat condition: a player has neither living creatures nor an empty owned tile on which to summon. Losing an army alone is not defeat.

**Design priorities:** clear and predictable rules; meaningful movement and facing; damage visibly changing units; deliberate Attack/Capture/Wait decisions, creature activation and positional blockades; and no runaway economy from early territorial control. There are no hidden hit rolls or conventional attack/defense stat comparisons.

### Status of rules

- **Agreed:** A rule we explicitly selected and want preserved.
- **Prototype default:** An implementation-ready starting value or resolution not yet fully playtested.
- **Open:** An important choice that has not been finalized.
- **Deferred:** An idea intentionally excluded from the initial playable build.

## 2. Theme and creature identities

The setting is Norse-inspired mythic fantasy. Shamans channel the runes of Yggdrasil to call forest spirits, spectral animals, draugr, trolls, giants, and legendary beasts. It is **not** a historical Viking simulation.

The aesthetic features carved wood and stone, glowing runes, ritual circles, forests, frost, auroras, and mystic light. Units should have instantly legible arrow positions, clear damage states, and recognizable silhouettes. A destroyed arrow should visibly shatter or go dark. Captured tiles should change color or acquire the controlling Shaman's rune effect. Decorative detail must never obscure the tactical board.

Creature cost bands are **agreed conceptually**, while individual creature stats/abilities remain provisional or open:

| Capacity | Creature examples | Intended tradeoff |
| --- | --- | --- |
| 1–3, small | Sprites, ravens, wisps, woodland creatures | Numerous, useful for territory coverage |
| 4–7, medium | Spirit wolves, bears, boars, draugr, trolls | Flexible battlefield presence |
| 8–10, large | Jötnar, dragons, legendary beasts | Powerful, but much less numerous |

### v0.4 playtest roster

These are editable v0.4 human-playtest values, not final balanced cards. Base cost means capacity and ordinary summoning AP (Gilded Jarl adds 1 AP). F/R/B/L are body-relative forward/right/back/left directions in the creature's default orientation. Movement is the maximum number of tile steps per turn.

| Creature | Cost | Combat style | Default arrows | Movement | Native ability |
| --- | ---: | --- | --- | ---: | --- |
| Wisp | 1 | Tactician | F | 3 | None |
| Raven | 2 | Berserker | F, L | 3 | Jump |
| Forest Sprite | 3 | Controller | F, B | 2 | Reach 1 |
| Spirit Wolf | 4 | Berserker | F, L, R | 3 | Pack Tactics |
| Draugr | 5 | Tactician | F, L, R | 2 | Ambush |
| Cave Bear | 6 | Controller | F, R, B, L | 2 | Armor 1 |
| Jötunn | 9 | Controller | F, R, B, L | 1 | Armor 2, Whirlwind |

See [Creature abilities](docs/CREATURE_ABILITIES.md) for exact initial ability semantics. Historical v0.3 numerical max armor in roster order: 2, 2, 3, 4, 5, 5, 8. These values are inactive in v0.4.

The implemented baseline uses cosmetic placeholder Shamans (**Seer of Ash, Frost Jarl, Raven Völva**). The v0.4 playtest uses eight title-based Shaman archetypes, each with a minor spell, a major spell and an optional passive, sharing the same creature pool. See [Shaman design drafts](docs/SHAMAN_DESIGN.md). These are not implemented or balanced yet.

## 3. Game modes and starting a match

**First prototype:** single-player skirmish. The player selects a Shaman; the opponent is a **randomly selected Shaman controlled by AI**. Both use the same core rules. A local two-player hot-seat mode is required for development and rules testing before AI integration. The baseline uses a simple selectable roster; the planned Shaman powers are specified in §12 and the linked design drafts. Deckbuilding, card drawing and elaborate factions remain **not decided**.

**Long-term vision:** asynchronous browser multiplayer with optional live games, player profiles, replays, and rankings. The first skirmish does not require accounts or a server.

A match begins on a grid battlefield with opposite starting sides. Most tiles are neutral, but **each player must begin with a small area of already-owned tiles** because creatures can only be summoned on owned tiles. **Historical v0.3 baseline:** each player owns the middle three tiles of their back row, mirrored on the opposite side (six owned tiles, 43 neutral). Both players start with zero creatures and zero victory points. The first player is selected randomly for each match; provide a development override for reproducible tests. Keep the starting layout and balance parameters configurable. **v0.4 default: 4 vs. 6 wider back-row deployment**, assigned by turn order after randomizing the first player. On a 7×7 board, in each player's role-local lower-side coordinate system, P1 owns back-row columns 1–4 and P2 owns columns 0–5 (zero-based); rotate 180° for the opposite side. This leaves 39 neutral tiles. Equal base 10 AP and 10 capacity (Gilded Jarl passive is the explicit capacity exception); no scoring handicap. Retain the original 3 vs. 3 baseline for comparison. This is a working design choice, not a claim about the current Spark implementation.

**Prototype map:** 7×7 tiles; 6×6 or 8×8 may be tested later. One creature occupies at most one tile. Special terrain, diagonal tiles, and multi-tile giant units are **deferred**.

Each tile has exactly one ownership state: **neutral, Player A, or Player B**. A tile's owner is independent of the creature currently standing there. Standing on a tile does **not** automatically capture it.

**Shamans are off-board.** They may eventually be represented visually behind their respective sides, but are not creatures, do not occupy tiles or consume capacity, and cannot be moved, targeted or attacked as board units.

**Perspective:** In single-player, the human's starting side is always at the bottom of the screen. In hot-seat, rotate the camera 180° when the active player changes so their starting side is at the bottom. Future multiplayer should offer the same relative perspective to both players. Camera changes never rotate the logical board or alter creature state.

## 4. Capacity and action points

### Creature capacity

**Agreed:** Each Shaman has **10 base total capacity** (Gilded Jarl has 12) for active summoned creatures, not a fixed five-creature limit. Every unit consumes capacity according to its cost.

Valid examples: five 2-cost sprites; a 7-cost creature plus a 3-cost creature; or one 10-cost giant.

**Prototype default:** Occupied capacity is released when a creature dies and leaves the board. A player may summon again as long as sufficient capacity and AP are available. Multiple copies of the same creature are allowed, limited only by normal capacity, AP, and valid summoning tiles.

### Action points (AP)

**Agreed direction, prototype figures:** Players have a deterministic **10 AP per turn**. Territory does **not** increase AP income. AP costs:

| Action | AP cost |
| --- | ---: |
| Summon creature | Equal to base capacity cost (Gilded Jarl +1 AP) |
| Move one tile | 1 |
| Rotate 90° | 1 |
| Initiate attack | 1 |
| Capture tiles | 1 per tile changing ownership, all-or-nothing (v0.3 control: flat 1 AP) |
| Wait (commit activation) | 0 |
| Dismiss eligible creature | 0 |
| Cast Shaman spell | 0 AP; consumes RP instead (§12) |

**Prototype default:** AP refreshes to 10 at the start of each player's turn, unused AP does not carry over, and a player may end their turn early. Multiple different creatures may act in one turn, but each activation must finish or be fully undone before starting another (§6).

Capacity governs **how much army is deployed**; AP governs **what happens this turn**; RP governs **when magic can be cast**. Territory is for **scoring and summoning locations**, not extra AP or RP.

## 5. Arrows, movement, and rotation

**Agreed:** An intact arrow provides movement, attacking, and capture reach in its direction, and is also one segment of a creature's life.

**Initial prototype:** four cardinal directions (**North, East, South, West**). Earlier eight-direction patterns, diagonal arrows, and extra arrow slots are **deferred**.

Creature arrow definitions are body-relative (F/R/B/L). In default orientation, F/R/B/L correspond to N/E/S/W from the owner's perspective. Use absolute logical board coordinates for rule evaluation and transform intact body-relative arrows by the creature's orientation. For example, a wolf with F/R/L arrows can move, attack, or capture forward, right or left relative to its current facing, but not backward. Losing its R arrow removes that body-relative direction even after rotating.

- A creature **dies immediately when it loses its last arrow**.
- Lost arrows **do not regenerate naturally**. Only specified spells or abilities may restore them.
- Arrow destruction **does not remove ownership of tiles captured earlier**.
- Intact arrows are **capture permissions**, not a passive aura that automatically flips or maintains tiles.

### Movement

**Agreed:** Units only move in directions of their current intact arrows. Each tile moved costs 1 AP.

**Prototype default:** Each step goes to one empty orthogonally adjacent tile; a creature can move multiple steps if each step is legal and paid for, subject to its remaining movement allowance. Units cannot share a tile or pass through an occupied tile. Movement into neutral or enemy-owned **empty** tiles is allowed and **does not change tile ownership**. Each step uses one point of the creature's movement allowance in addition to 1 AP. Maximum movement is a configurable creature stat; remaining movement resets to its maximum at the start of the owner's turn and does not accumulate. Unspent AP cannot bypass the movement limit.

### Rotation

**Agreed:** Rotating a creature **90° clockwise or counter-clockwise costs 1 AP** and consumes no movement allowance. A 180° turn requires two separate 90° actions (2 AP). A creature can rotate even after using all its movement allowance, provided it is still eligible to act and has AP available. All remaining arrows change their facing together. Missing arrows stay missing. Thus a creature with only N can rotate clockwise to have only E.

Movement and rotation can happen before a creature attacks or captures. They do not, by themselves, exhaust the creature.

## 6. Creature activation, exhaustion and undo

**Agreed, v0.2:** An Advance Wars / Fire Emblem-style activation model replaces the earlier ability to interleave different creatures' movement within a turn. The shared AP budget still applies.

- Only one creature can be actively controlled at a time. Selecting or inspecting a creature alone does not commit anything.
- During an activation, the creature may move and rotate in any order within its remaining movement allowance, intact arrow directions and the player's AP.
- Movement and rotation are provisional until the player chooses **Attack, Capture or Wait**. Each of these three actions commits the activation and exhausts the creature. Wait costs 0 AP and can be used without moving or rotating.
- While any provisional movement or rotation remains, the player cannot switch creatures, summon, dismiss, or end the turn.
- Allow undo of the active creature's provisional moves and rotations in reverse order. Restore the exact previous position, orientation, spent AP and movement allowance in normal mode. With optional fog of war, movement AP is not refunded; Ambush-resolved movement cannot undo the resolved reaction (initial safeguard). If all provisional actions are undone, the player may deselect and select another creature. Returning to the same location by spending additional movement is not the same as undoing.
- Once committed, actions cannot be undone. Combat, capture, summoning, dismissal and random outcomes are not reversible; undo cannot reroll randomness.
- End Turn is blocked until pending movement/rotation is committed or fully undone. A mere selection without pending changes does not block End Turn. Unused, unexhausted creatures need not explicitly Wait before ending a turn.
- Exhausted creatures cannot take another normal voluntary action that turn, including movement, rotation, attack, capture, Wait or dismissal.
- **Newly summoned creatures begin exhausted**. They cannot immediately move, attack, capture or be dismissed.
- Exhaustion clears and remaining movement resets to its maximum at the **start of that creature owner's next turn**.
- An exhausted creature can **still defend and counterattack normally** when attacked.
- **Prototype default:** Automatic counterattacks do not consume AP or change a creature's voluntary exhaustion state.

**Extensibility:** Exhaustion and remaining movement allowance are independently mutable creature state, not a permanent once-per-turn flag. A future spell or ability may clear exhaustion, restore movement, or both; a refreshed creature may activate again if otherwise legal and AP permits. Do not implement unspecified refresh effects. Shaman spells are separate committed actions, with timing defined in §12.

Example: A wolf moves twice (2 AP, two movement steps), rotates (1 AP), and captures two tiles (2 AP). It is exhausted, even though its Shaman has 5 AP left. Before Capture, the player could undo those moves and rotations. After Capture, the player can only activate another eligible creature unless a future explicit effect refreshes the wolf.

## 7. Summoning onto owned territory

**Agreed, latest rule:** A creature may only be summoned onto an **empty tile currently owned by its Shaman**. The Shaman must have enough unused capacity and AP. Pay AP equal to the creature's capacity cost; the unit occupies the tile and starts exhausted. It spawns facing the opposing Shaman's starting side (not toward a nearby enemy), with its predefined body-relative arrow set intact. The player does not choose a different initial facing for free; subsequent rotation costs AP. Both players see a default F/R creature as forward/right from their own perspective.

**Unrestricted forward summoning is intentional:** Any empty owned tile is valid, **even deep in enemy territory or beside an enemy creature**. There is no proximity restriction, no fixed home deployment zone once the game begins, and no requirement for a contiguous path of owned tiles.

Example: A small sprite captures an isolated tile near the enemy side. On a later turn, the Shaman could summon an 8-cost giant there if the tile remains owned and empty, and 8 AP and 8 capacity are available.

**Not a rule:** Requiring newly captured tiles to be adjacent to already-owned tiles was considered, but **do not add it yet**. Same for restrictions on summoning close to enemies. Test unrestricted play first.

### Dismissal

**Agreed, v0.2:** A player may dismiss an owned, non-exhausted creature during their own turn for **0 AP**. Dismissal removes the creature and immediately releases capacity without refunding spent AP or changing tile ownership. Newly summoned and already exhausted creatures cannot be dismissed. This prevents using a creature to attack or capture and then replacing it in the same turn. Summoning and dismissal are blocked whenever an activation has uncommitted moves or rotations. Dismissal is committed, not undoable; it must trigger the usual elimination check.

## 8. Combat: when can creatures attack?

**v0.4 default:** a voluntary attack is a deliberate 1 AP action that commits the activation and exhausts the attacker. The target must be an enemy along a usable cardinal arrow within legal range (base 1; Reach extends range). Occupied intervening tiles block attacks. Ambush is the explicit automatic reaction exception. Whirlwind attacks every legal enemy target as one 1 AP action.

- If A can reach B but B cannot legally reach back, only A hits.
- If both can reach each other, both hit simultaneously unless an ability suppresses the counter.
- If A cannot reach B, A cannot initiate the attack.

Exhausted defenders still counter. A counter is free and does not exhaust the defender. Attacks never automatically advance the attacker, capture land or convert creatures.

**Simultaneous transaction:** validate initiating action, spend AP if voluntary, snapshot participants, arrows, range, ability states and all eligible returns; determine outcomes/required arrow choices from that snapshot; apply damage and consumption of Armor charges together, remove dead creatures, award RP, check elimination and complete the action. A defender can counter even if the initiating hit destroys its return arrow or kills it. No counter-counterattack. Controller input pauses the transaction; no other voluntary actions while unresolved. For Whirlwind, every eligible defender returns once; allocate multiple incoming hits against the same target in deterministic order, never reward overkill. Pack Tactics suppresses legal returns; Shield Wall prevents counter damage. Ambush is compulsory once per enemy turn when an enemy enters legal reach by movement; the target may legally counter. See [ability rules](docs/CREATURE_ABILITIES.md).

**Historical v0.3 comparison:** apply the initiating hit first; only a surviving defender retaining a return arrow counters. Keep both resolution orders configurable for regression tests.

## 9. Arrows and consumable Armor

**v0.4:** arrows are the universal durability resource. Each successful hit breaks one intact arrow unless absorbed by Armor or modified by an explicit spell. Armor X starts with X consumable charges; each non-piercing hit consumes one charge and breaks no arrow. No automatic recharge. Native charges: Cave Bear 1, Jötunn 2, everyone else 0. Runewarden and Lifekeeper explicitly modify charges (see §12). An unblocked hit may break up to two distinct arrows with Bloodcaller Cleave; one charge absorbs the entire hit unless piercing. Piercing bypasses without consuming charges. Losing the final intact arrow kills the creature and frees capacity. Disabled arrows remain intact for survival and can be broken.

**Historical v0.3 comparison:** numerical current/max armor, 1/2/4 matchup damage, crossing zero breaks one arrow and resets armor to maximum, excess damage discarded. This mode is not the default and numerical armor does not coexist with consumable Armor by default.

## 10. Combat styles: arrow selection

All creatures retain their combat style. The numerical damage triangle is inactive in v0.4; style instead determines arrow selection for voluntary attacks, counterattacks and reactions.

| Style | Arrow-breaking rule |
| --- | --- |
| Controller | Owner chooses which intact target arrow to break; auto-select if only one. |
| Berserker | Seeded random intact arrow; without replacement for multiple breaks. |
| Tactician | First intact arrow in absolute world North → East → South → West order. |

Relative priority (facing damage source first, then clockwise) is the Unbound passive in the tested profile; ordinary Tactician retains absolute priority. Do not silently apply relative priority globally. Controller choices are owned by the attacking/counterattacking player even off-turn. Disabled arrows are legal break targets. Seeded gameplay selection is separate from cosmetic effects; previews and animations must not change RNG or outcomes.

Historical numerical-armor matchup: Berserker beats Controller, Controller beats Tactician, Tactician beats Berserker. Advantage 4, neutral 2, disadvantage 1.

## 11. Capturing territory: an active action

**Agreed, latest revision; this supersedes earlier passive influence drafts.**

A non-exhausted creature may finish its activation with **Capture**, spending **1 AP per eligible tile that changes ownership**. It claims every eligible adjacent tile toward which it has a usable arrow simultaneously, all-or-nothing. Insufficient AP disables the action rather than allowing a partial selection (Gilded Jarl restriction is an explicit exception). Each eligible tile becomes owned by its Shaman, whether previously neutral or enemy-owned. The creature is then **exhausted**.

**A tile occupied by an enemy creature cannot be captured.** The enemy must move away or be defeated before the tile can be captured in a **later Capture action**. Enemy occupation blocks **that tile only**, not all other directions of the capturing creature.

- One Capture action can claim multiple tiles; the historical flat 1 AP cost is retained as a comparison configuration.
- Arrows pointing off the map produce no capture target.
- Enemy-occupied tiles are skipped; other legal targets are captured normally.
- Only **enemy** creatures block capture. **Prototype default:** Friendly-occupied tiles can be captured.
- Capturing an already-owned tile has no additional effect.
- A creature does **not** automatically claim the tile under its own feet: Capture reaches **adjacent arrow-pointed tiles**.
- A creature need not start on friendly territory and **does not need to capture adjacent to previously owned land**.
- **Prototype default:** If no eligible tile would change ownership, disable Capture rather than spending AP uselessly.

**Example:** A wolf has N/E/S/W arrows and chooses Capture. The North tile is neutral, East is empty enemy territory, South has an enemy bear, and West contains a friendly creature on neutral ground. One 3-AP Capture claims **North, East, and West**, but not South. The wolf is then exhausted. Even if the bear is killed later, South does not flip until another Capture action reaches it.

### Ownership is persistent

**Agreed:** Once a tile is captured, it stays owned until an opponent actively recaptures it. A creature moving, rotating, dying, or losing an arrow **does not** retroactively unclaim previous captures. Merely occupying an opponent-owned tile does not change its owner. **There is no passive per-frame influence recomputation, ongoing aura contest, or automatic territory flip.**

An owned tile can immediately become a legal summoning location if empty and the Shaman can pay its costs. Unrestricted, disconnected forward summoning is currently allowed.

## 12. Shamans, Rune Points and spells

**Accepted initial v0.4 playtest kits (December 10, 2026); implementation pending.** Preserve the v0.3 playable baseline for comparisons. Territory wins the game; combat earns the power to change the game. Spells must be desirable enough to motivate fighting and reward or enable further engagements, not replace combat or accelerate passive expansion.

Each Shaman has a **minor spell**, a **major spell**, and an optional **passive**. Both spells draw on one RP pool; costs are individually authored per Shaman. Shaman identities use Norse-inspired titles, not personal names. No capture-specialist (Sami-style) Shaman is planned. The eight tested armorless kits, base minor/major RP prices (2–4 / 7–12 RP), exact effects and simulation summary are in [SHAMAN_DESIGN.md](docs/SHAMAN_DESIGN.md). Use these for initial implementation; final balance remains open.

### Rune Point economy

- Start at 0 RP. Each Shaman's current major spell cost is their RP cap. Excess RP is discarded, not carried above the cap.
- Award RP immediately when a committed combat resolution finishes; the RP can be used later in the same turn. RP persists between turns. Do not bank rewards until end turn or remove RP already earned when casting.
- Reward actual enemy arrow breaks and kills from voluntary initiated attacks. Weight by target creature's base summoning/capacity cost. No reward for absorbed Armor hits, Ambush reactions (reference test), friendly casualties, discarded overkill, receiving damage, being killed, dismissal, territory, passive income or spell effects themselves.
- Implement a configurable counterattack RP multiplier from the start, including 0 (disabled). Initial test default: 0; a lower-than-offensive positive value may be tested. Counterattacks earn only for damage, breaks and kills actually inflicted, never for receiving damage.
- v0.4 additive reward = target base cost × (0.50 × arrows broken + 1.00 × kills), including the final arrow plus kill. Apply counterattack multiplier only to eligible counterattack rewards (default 0). Historical numerical-armor mode optionally adds 0.10 × actual armor damage inside the parentheses; inactive in v0.4. Respect cap and lockout.
- Support fractional RP and fractional spell costs. Use deterministic numeric representation and rounding; exact precision is an implementation choice to document and test.

### Spellcasting and RP lockout

- Cast at any point during one's own turn, including just before End Turn, provided there is no uncommitted movement/rotation or unresolved combat/choice. One spell total per own turn, minor **or** major. No reactive/off-turn casts.
- Minor spell: require sufficient RP, subtract its current cost, retain the remainder. Example: 5 RP minus a 3 RP minor spell leaves 2 RP.
- Major spell: require a full RP meter, consume the entire pool. Its current price and cap are identical.
- A valid cast is committed, costs RP rather than AP, and cannot be undone. Invalid or cancelled targeting does not spend RP, increment fatigue or trigger lockout.
- On casting, lock all further RP generation for that Shaman through the rest of their turn **and through the opponent's following turn**. Unlock at the start of the caster's next turn; previously earned RP is retained. The opponent's own RP generation is unaffected by this lockout.
- Temporary effects normally expire at the end of the opponent's following turn; explicitly specified offensive-only effects may end at the caster's turn end. Healing and arrow restoration persist. No emergency spells after elimination.

### Rune Fatigue

Implement configurable cumulative spell-cost escalation from the start. A rate of 0 must disable escalation without disabling spellcasting. Both minor and major casts increase a shared per-Shaman cast count, and both future spell costs and the RP cap increase together. Preserve fractional prices and the RP remaining after a minor cast; increasing the cap never grants free RP.

Prototype formula to test (not final): current cost = base cost × (1 + cast count × fatigue rate). Pay the pre-cast cost, then increment the count and recalculate both prices and the cap. For example, a 3 RP minor costs 3.6 after one cast with a 20% rate. The v0.4 starting rate is 0.20; retain 0 and other nonnegative rates for comparisons. Expose fatigue rate, counterattack multiplier and reward coefficients in development Tweaks/match configuration; potential custom-game settings later. Record settings in match/replay data. Keep base minor price positive and below base major price.

### Effects and vocabulary

Heal means numerical armor recovery in the historical mode only; Restore means recover a destroyed original arrow or explicitly specified native Armor charges. Neither implies automatic recovery. Disabled arrows are intact for survival but cannot grant movement, attack, counterattack or capture in their direction; destroyed arrows remain missing until restored. Stun disables all arrows and rotation while active, not their existence or susceptibility to damage. Reach increases attack range, not movement/capture range. Range/path rules and initial spell effects are specified in the linked playtest documents. Refresh means clear exhaustion; movement allowance restoration is a separate effect. Shield protects against a specified damaging effect. Effects should modify existing mechanics rather than add parallel combat stats.

### Design experiments and sequencing

The v0.4 reference profile combines per-tile capture, 4v6 wider deployment, armorless simultaneous combat, assigned abilities and eight Shaman kits. Keep independent toggles and versioned configurations for ablations, including historical numerical armor, sequential resolution, flat capture, symmetric territory, zero fatigue and no abilities/spells. Ordinary Tactician remains absolute priority. Compare first/second-player balance, combat vs capture frequency, RP earned/wasted/spent, casts and timing, VP margin, and creature diversity. Prioritize human playtests before rebalancing Gilded Jarl and Runewarden. See the [design experiment board](https://trello.com/b/On9TcoRz/runes-of-yggdrasil).


## 13. Scoring and victory

**Agreed:** Players earn cumulative victory points from currently owned tiles. Territory never generates extra AP. The primary objective is cumulative scoring, not instantly owning 51% of the map or merely destroying the opponent's deployed army.

**Agreed, v0.3 — individual turn scoring with round-end victory:** At the end of each player's turn, award only that player 1 victory point per tile they currently own. Neutral tiles score zero. Ownership, not occupation, determines points. Points already awarded are cumulative and are not removed when a tile is subsequently captured. The default victory threshold is **100 cumulative points**, configurable in match creation. This replaces v0.2 simultaneous round-end scoring as the default rule, not as a player-facing option.

Example: Blue owns 17 tiles when ending its turn and receives 17 points immediately. Red then plays and owns 12 tiles when ending its turn, receiving 12 points. If Red recaptures a tile Blue scored earlier in the round, both may earn a point from that tile in their respective scoring steps. Both still receive the same fixed AP next turn.

**Agreed resolution:** Score-based victory is evaluated only after the second player has ended their turn and received their points for that round. Reaching the threshold on the first player's turn does not end the match; the second player still receives their full turn and scoring opportunity, unless total elimination ends the match earlier. At round completion, if either score reaches or exceeds the configured threshold, the higher cumulative score wins; identical scores at or above the threshold result in a draw. Scores are not capped at the threshold. If neither qualifies and the round limit has not been reached, continue. For example, if Blue reaches 107 on its turn and Red reaches 104 on its turn, Blue wins at round end; if Red reaches 110, Red wins. No overtime or additional round-end scoring is needed.

### Total elimination

A player loses immediately if **both** conditions hold:

1. They have no living creatures on the board.
2. They have no empty tile that they own on which they could summon.

A player with no creatures can continue if they have an empty owned tile, even if they have insufficient AP at that moment. A player with creatures can continue even if they own no territory. A player with no creatures whose remaining owned tiles are all occupied by enemies loses: ownership and occupation are distinct, and blockading can therefore cause elimination without capture.

Check elimination at the end of each fully resolved committed action, including all resulting counterattacks and required choices, even during the opponent's turn. Do not check during provisional movement, rotation, intermediate combat states or animations. Elimination takes precedence over subsequent turn-end scoring and round-end victory evaluation. Finish all already-declared creature reactions; no emergency spells to prevent elimination. Simultaneous elimination of both players, if reachable, remains an open edge case; do not silently decide a winner.

### Match length and first-player balance

Match creation should support an optional round limit, with no round limit by default. When a configured limit is reached, finish the full round with both individual turn-end scoring steps completed, then end the match with the higher cumulative score winning or equal scores drawing. Do not award extra points at the round boundary. No separate stalemate detector for the prototype.

Randomize the first player each match. The implemented 3 vs. 3 baseline has no compensation; the provisional next-playtest standard uses 4 vs. 6 wider deployment (see §3). Individual turn-end scoring removes the specific v0.2 advantage of the second player being able to recapture a contested tile before either player scores. Deferring victory evaluation to round end preserves equal completed turn counts for score-based wins. Other turn-order advantages may remain; measure first-player and second-player win rates separately before considering compensation.

## 14. A sample turn

1. **Start:** Blue has 10 AP. Its creatures recover from exhaustion; it has some remaining capacity.
2. **Move:** Blue moves its wolf to a legal empty adjacent tile for 1 AP.
3. **Rotate:** Blue rotates the wolf clockwise to face more useful tiles for 1 AP.
4. **Capture:** Blue spends 1 AP per eligible adjacent tile that changes ownership, capturing all such tiles indicated by the wolf's usable arrows. An enemy-occupied tile remains protected. The wolf is **exhausted**.
5. **Summon:** One newly captured empty tile is now friendly territory. If Blue has enough unused capacity, it may spend 4 AP to summon a 4-cost creature directly there. That creature enters **exhausted**.
6. **Other units act:** Blue can spend remaining AP activating **different non-exhausted creatures**, each ending in Attack, Capture or Wait.
7. **End / score:** Blue ends its turn and immediately gains 1 point per owned tile. Red starts its turn with the same 10 AP budget and plays by the same rules, even if Blue has already reached the score target.
8. **Round completion:** Red ends its turn and gains 1 point per tile it owns at that moment. Evaluate the score target and optional round limit under §13 without awarding additional points; otherwise begin another round. Total elimination can end the match earlier.

The central choice each turn: **expand your army, reposition it, damage the enemy, or commit creatures to capturing territory**.

## 15. AI and UX requirements for skirmish

The AI must use the same commands, legality checks, AP, capacity, summoning restrictions, arrow patterns, activation, exhaustion, movement allowance, dismissal, combat, and capture rules as the human. Start with one heuristic difficulty level using legal-action generation and weighted evaluation; value tile gains, good forward summons, favorable attacks, avoiding counterattacks, preserving critical arrows, blockading and threatening the opponent's scoring. Keep evaluation weights and planning depth configurable for future difficulty levels. Difficulty should come from decision quality, not extra resources or altered combat rules.

**Scoring integration (v0.3):** AI evaluation must value territory captured on its own turn for immediate turn-end points; an opponent's potential retake affects future ownership and the opponent's score, not points already earned. Evaluate score races through the round-end victory check, including the remaining turn when the first player crosses the threshold. Update scoring events, HUD, action log and automated tests. Re-establish AI benchmarks under v0.3 with matched seeds/configurations and record the first-player/second-player results separately. Preserve v0.2 benchmarks as historical data; do not treat cross-ruleset scores or win rates as direct measures of AI improvement.

The UI should always show current player, turn/round, AP, used/total capacity, scores, tile owners, creature arrows (including missing ones), remaining consumable Armor charges (if any), combat style, remaining/max movement and exhaustion. Selecting a creature should highlight legal movement, attack targets, and all eligible Capture tiles. Previews should show possible arrow breaks, Armor consumption, eligible simultaneous counters, abilities and RP rewards; numerical 1/2/4 damage only in the historical mode. Controller choices must be made by their owner, and Berserker randomness should be explicit (§10).

**Contextual controls:** Selecting an empty friendly-owned tile shows summoning options. Selecting a friendly unexhausted creature shows only relevant legal creature actions (movement, rotation, Attack, Capture, Wait, dismissal where eligible, and undo where applicable). Exhausted creatures remain inspectable, with no normal voluntary gameplay actions. During provisional activation, do not show unrelated summoning/dismissal actions; End Turn remains disabled until commitment or full undo. Selecting a creature must not expose an unrelated summoning button. The rules engine independently enforces these restrictions, even if the UI never presents the illegal action.

Mobile-first controls should support touch without hover or tiny hotspots. Use temporary hot-seat controls and a mirrored player-relative camera for the initial rules tests. During a Controller counterattack in hot-seat, make the required decision owner clear even when it is not their turn.

## 16. Deliberate non-rules and open decisions

| Topic | Status | Guidance |
| --- | --- | --- |
| Passive influence automatically capturing tiles | **Replaced** | Only the **Capture action** changes ownership. |
| Only capturing beside already-owned land | **Deferred** | Do **not** implement yet. |
| Restrictions on forward summoning near enemies | **Deferred** | Do **not** implement yet. |
| Taking control of enemy creatures after combat | **Rejected for baseline** | Kill removes units; ownership capture concerns **tiles**. |
| Chain combos | **Open/deferred** | Desired as an idea, but no finalized trigger or effect. Do not improvise automatic chain flips. |
| Diagonal arrows / eight-direction boards | **Deferred** | Begin with cardinal directions. |
| Damage / durability | **v0.4 playtest default** | One arrow per unblocked hit; explicit Cleave exception; consumable Armor; numeric armor historical only. |
| Counterattack timing | **v0.4 playtest default** | Eligibility before either hit; simultaneous outcomes; sequential historical control. |
| Unit cards, hands, deck draw, roster replenishment | **Open** | Start with a selectable pool. |
| Unique Shaman passives and faction rules | **Design agreed / kits provisional** | Two spells and optional passive; shared roster. See §12 and Shaman drafts. |
| Map size, starting territories, first-player balance | **Prototype default** | 7×7; implemented baseline 3 vs. 3; next-playtest standard 4 vs. 6 wider deployment. No initial creatures; random first player. Balance remains subject to testing. |
| Exact unit list, armor/capacity/arrows, movement range | **Prototype default/open** | Seven provisional test creatures in §2; final stats and unique abilities remain open. |
| Spells, shields, buffs, targeting | **Design agreed / details open** | RP rather than AP; one cast per turn; lockout and configurable fatigue/counterattack RP (§12). Individual kit details remain provisional. |
| Match length, score ties, stalemates | **Agreed/prototype default** | Individual turn-end scoring; round-end victory check; configurable threshold (100 default), optional round limit, highest score wins and exact ties draw; no separate stalemate detector. |
| Total elimination | **Agreed** | No living creatures and no empty owned summoning tile after a complete committed action. Simultaneous elimination of both players remains open. |
| Interleaving unit movement | **Replaced** | One activation at a time; Attack/Capture/Wait commits and exhausts. |
| Reactive spells / quick effects | **Deferred / not baseline** | No interruptions or rescue effects; future refresh spells may modify exhaustion and movement. |
| Multiple AI difficulty levels | **Deferred** | One non-cheating configurable heuristic opponent initially. |
| Tactician directional priority and perspective | **Prototype default / experiment** | Current N/E/S/W baseline; test relative facing-source-first clockwise priority separately (§12). |
| Multi-tile giants, terrain, special tiles | **Deferred** | Keep the initial board simple. |

### Questions for playtesting

### Historical armorless combat experiment and creature viability

Evaluate direct arrow destruction (one arrow per successful attack/counterattack) without numerical armor, using both capture pricing rules and no Shaman powers or creature abilities initially. Preserve the existing armor rules as a reversible baseline. See the independent [Python comparison script](scripts/yggdrasil_armor_sim.py); run from the repository root with `python scripts/yggdrasil_armor_sim.py 60 armor_results.json` (18 scenarios × 60 seeds = 1,080 matches; Python 3.8+, standard library only). This shallow heuristic experiment uses a 20-round safety limit, omits dismissal, retains baseline absolute Tactician arrow priority, and favors cheap recruits; it does not establish actual Spark balance. In the recorded 60-seed runs, no Jötunn was voluntarily recruited in any of the 12 unrestricted scenarios, with or without armor. Heavy-start scenarios force initial heavy recruitment, so are not evidence of voluntary viability.

A 9-cost Jötunn occupies 90% of standard capacity, allowing at most one Wisp alongside it. With armor removed, the 6-cost Cave Bear has identical arrow layout and combat style, higher movement (2 vs 1), and lower cost. In the armorless no-ability control, four successful hits from 1-cost Wisps could destroy a full-arrow Jötunn, although actual attack access, movement/AP, arrow choice and counterattacks constrain the exchange. High-cost creatures need a meaningful tactical payoff for lost activation count, summoning tempo and board presence. Do not merely make them unkillable. If armorless combat is adopted, design creature-specific roles/abilities (e.g. Armor absorbing one hit or Reach) and/or revise costs before finalizing the roster. These are concepts, not approved mechanics. Test swarm vs elite compositions, actual AP exchange, voluntary recruitment rates, damage/arrow breaks, territory and win rates; retune RP and affected Shaman kits after selecting combat rules. The v0.4 playtest now adopts armorless combat and assigned abilities; creature costs remain unchanged for initial tests.

### Creature abilities, simultaneous combat and fog of war

See [Creature abilities and armorless combat](docs/CREATURE_ABILITIES.md) for the candidate ability pool and roster, including Armor X, Reach X, Whirlwind (optional friendly fire), Canto X, Jump, and Spirit Wolf Pack Tactics: an attacking wolf with a usable arrow pointing at an ally suppresses the defender's counterattack.

Simultaneous combat and assigned creature abilities are the v0.4 default. Numerical armor and sequential counters remain comparison configurations.

Optional fog of war: own territory/creatures and cardinally adjacent tiles are visible independently of arrows. Neutral/enemy-owned tiles outside visibility are hidden. Movement undo restores position but does not refund spent movement AP when fog is enabled. Off by default; hidden-information validation, rotation refunds and interaction with Ambush need tests. See ability document.

For first-player balance, use 4 vs. 6 wider back-row deployment as the provisional standard, retaining symmetric and other asymmetric starting configurations as controlled comparisons while preserving equal AP and capacity. Avoid assuming that territorial-only balance generalizes to aggressive play.

### Additional playtest questions (including historical control comparisons)

- Does armor durability (including full armor resets and one break per hit) make nonlethal combat too costly relative to capturing and recurring VP? Measure hits/activations to first break and kill, AP/VP opportunity cost, and match length before adjusting armor or arrow counts. RP should encourage combat, not mask an otherwise unrewarding core action. Test durability independently of capture pricing and spells; see [Shaman balance notes](docs/SHAMAN_DESIGN.md#implementation-and-balance-checklist).

- Can swarms overwhelm large creatures by covering too much ground? Is a giant worth 8–10 capacity?
- Is 1 AP to capture *all* eligible arrow-facing tiles too efficient?
- Is unrestricted deep-territory summoning tactical or oppressive?
- Does activation and exhaustion make the Attack/Capture/Wait choice genuinely interesting? Do movement limits distinguish creature roles?
- Is zero-AP dismissal balanced, given that exhausted creatures cannot be dismissed?
- Are first-player and second-player outcomes balanced under individual turn-end scoring with round-end victory checks? Is blockading a fair alternative to capturing territory?
- Does armor-reset arrow destruction create enough attrition without dragging matches out?
- Is the target score and board size appropriate for short skirmishes?
- What specific, constrained combo mechanic would be fun without an unfair cascade?

## 17. Prototype acceptance checklist

- [ ] Retain the 7×7 baseline with three mirrored middle back-row owned tiles per side; support the provisional 4 vs. 6 wider layout selected by randomized turn order. No creatures, zero scores and equal base AP/capacity (Gilded Jarl exception; test override available).
- [ ] Select one of eight Shaman kits (cosmetic-only historical control), use a random AI-controlled opponent when AI exists, and support hot-seat testing.
- [ ] Summon only on an empty owned tile with sufficient AP and free capacity, including isolated owned tiles beside enemies; allow duplicates.
- [ ] New summons face the enemy starting side with the correct default body-relative arrows and begin exhausted.
- [ ] Human camera shows own side at bottom; hot-seat flips view without changing game state.
- [ ] Move only to an empty orthogonally adjacent tile in an intact arrow direction; spend 1 AP and one movement step. Movement caps reset each owner turn.
- [ ] Rotate 90° in either direction for 1 AP, without consuming movement allowance or healing arrows; 180° takes two steps.
- [ ] Only one provisional activation at a time; block switching, summoning, dismissal and End Turn until fully undone or committed.
- [ ] Undo restores exact prior position, orientation, AP and movement allowance in normal mode; full undo permits switching. In fog mode spent movement AP is not refunded; Ambush-resolved movement is committed (initial safeguard). No undo after commitment.
- [ ] Attack, Capture and zero-AP Wait commit and exhaust; exhausted units cannot voluntarily act again, but can counterattack. Explicit future refresh effects can independently change exhaustion and movement.
- [ ] Dismiss only own non-exhausted creatures during own turn for 0 AP; release capacity, retain owned territory, no AP refund.
- [ ] Attack costs 1 AP; snapshot legal counter before damage, even if defender dies or loses its return arrow; no counter-counter. Test historical sequential mode separately.
- [ ] Unblocked hit breaks one arrow; Armor charge absorbs one hit; explicit Cleave/piercing exceptions; test old numerical armor reset in historical mode.
- [ ] Apply Controller choice (including off-turn counterattacks), Berserker seeded random selection, Tactician fixed selection; 1/2/4 matchup damage only in historical mode.
- [ ] Berserker preview and blinking reveal do not modify gameplay RNG or the selected outcome.
- [ ] Kill units when their last arrow breaks; free capacity.
- [ ] Capture spends 1 AP per eligible ownership change, all-or-nothing, and flips all eligible arrow-directed adjacent tiles; enemy-occupied tiles are skipped, friendly-occupied targets allowed, and the tile under the creature is not automatically captured.
- [ ] Ownership persists when creatures move, rotate, die, are dismissed or lose arrows. No adjacency-to-owned-territory requirement, passive capture or territory-generated AP.
- [ ] Check total elimination after each complete committed action, including counterattacks; no premature checks on reversible movement or intermediate combat.
- [ ] Award only the ending player points for their currently owned tiles; verify that recapture does not remove previously earned points and no duplicate points are awarded at the round boundary.
- [ ] First player crossing the threshold does not prematurely end the match; second player scores normally, then higher qualifying total wins or equal totals draw. Verify threshold overshoot, round cap with scores below threshold, and immediate elimination precedence.
- [ ] AI, HUD, scoring events and logs reflect individual turn scoring; benchmark comparisons use the same rules version and report turn-order balance.
- [ ] Contextual UI only offers relevant legal actions; human and AI commands are validated by the same rules engine.
- [ ] Same initial configuration, seed and recorded commands reproduce the same gameplay results under the same rules/data version.

### v0.4 Shaman/RP acceptance checks (implementation pending)

- [ ] Immediate capped RP from actual initiated enemy breaks and kills (numerical damage only in historical mode); configurable counterattack multiplier including zero; no RP for receiving damage or discarded overkill.
- [ ] Minor retains remainder, major drains full meter, fractional costs, insufficient RP and invalid/cancelled casts have no side effects.
- [ ] Same-turn earn-and-cast works; one cast per turn, no casts during pending activation or combat; lockout through enemy turn, unlock next own turn.
- [ ] Both casts increase shared Rune Fatigue count; rate 0 leaves costs unchanged; cap tracks major cost without refilling; test fractional values and reproducibility.
- [ ] HUD shows RP balance, cap, both current prices, availability and lockout; forecast does not mutate state. AI uses identical legal spell commands; preserve match settings and events in replay.
- [ ] Implement all eight initial playtest kits as documented; verify disabled vs destroyed arrows, Stun/Reach, expiry, elimination, passive/temporary modifiers and every ability. Unresolved passives remain absent.

## 18. Unity Spark prototype implementation

The December 2026 Spark design review approved the following architecture in principle. These are implementation guidelines for the prototype, not extra gameplay mechanics.

- A single authoritative **MatchRules** engine owns legal-action validation and resolution. Human, hot-seat and computer-controlled players submit the same commands.
- Keep logical match state (board, ownership, creature IDs, body-relative arrows, orientation, armor, capacity, AP, movement allowance, exhaustion, current player, round, score and pending combat/activation) independent of 3D objects and UI.
- Keep creature and Shaman definitions, spell costs/effects and match settings data-driven. Planned state includes RP, shared cast count, spell/RP lockout, status expiry and independent intact/disabled arrows; spell commands use the same deterministic MatchRules validation as other actions. Separate presentation, input, AI evaluation and gameplay rules. Represent provisional activation/undo and pending Controller decisions explicitly.
- Use seeded gameplay randomness, a new randomly generated seed per match, and a manual seed override for testing. Log initial configuration, seed, rules/data version, committed commands and required choices, and gameplay events for debugging and replay. Preserve deterministic ordering; cosmetic randomness is separate. Replay can be reconstructed from the initial state and command history with the same rules version; a full replay UI is deferred.
- Provide automated rules tests, deterministic scenarios and manual hot-seat playtests. Verify platform scripting capabilities through small practical probes; do not assume traditional Unity C# APIs are available in Spark.
- Keep visuals minimal until the complete gameplay loop is tested. No expensive custom art or unnecessary animation in the rules-first prototype.

### Phased development

Phase 0 (starter template removal, fixed camera, placeholder 7×7 board and scripting probes) was reported complete by Spark. The following is a high-level implementation order, not a claim that subsequent phases have been completed:

1. Rules core: board, match configuration, deterministic state/commands, capacity/AP and initial rules tests.
2. Creature definitions, summoning/dismissal, orientation, movement, rotation, provisional activation, undo and Wait.
3. Armorless simultaneous combat, consumable Armor, arrow selection, counterattacks and pending Controller input; preserve v0.3 controls.
4. Capture, scoring, elimination, complete hot-seat matches and regression tests.
5. One AI opponent using the same legal commands; test balance and game length.
6. Native creature abilities and RP economy; all eight v0.4 Shaman kits; optional fog of war separately. Presentation, creature models, effects and contextual interface polish.

Each phase should preserve previously tested behavior and report assumptions or unresolved rules before implementing them. The original Unity 6 technical plan remains a reference for traditional Unity development, not a requirement to use unsupported APIs in Spark.


---

### Source-of-truth note

**This README reflects the newest agreed design.** Never silently substitute previously discussed passive influence, enemy-monster conversion, automatic arrow recovery, unrestricted spawning on neutral tiles, or territory-generated AP. The December 8, 2026 Spark questionnaire decisions supersede conflicting v0.1 rules, notably unrestricted interleaving of creature actions and the absence of a total elimination condition. The later December 8 v0.3 decision replaces v0.2 simultaneous round-end scoring with individual turn-end scoring and round-end victory evaluation. The December 10 v0.4 human-playtest profile supersedes the earlier design defaults for combat, capture, layout, creature abilities and Shaman kits while retaining v0.3 comparisons. This is a design approval to implement, not a claim of implementation. No final balance is implied. When an item is marked *open*, log a design decision before building it as a permanent rule.

**Every arrow matters. Every tile matters.**