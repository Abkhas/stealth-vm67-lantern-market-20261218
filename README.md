# THE LANTERN MARKET MASKS

[![make.fun](https://make.fun/badge/best-stealth-game-20261216-1200.svg)](https://make.fun/c/best-stealth-game-20261216-1200)
[![rank](https://make.fun/badge/best-stealth-game-20261216-1200/Abkhas/stealth-vm67-lantern-market-20261218/rank.svg)](https://make.fun/c/best-stealth-game-20261216-1200)
[![reward](https://make.fun/badge/best-stealth-game-20261216-1200/Abkhas/stealth-vm67-lantern-market-20261218/reward.svg)](https://make.fun/c/best-stealth-game-20261216-1200)

**Douse the row. Swap the mask. MARA hunts the old face.**
You are the purse-runner crossing a festival night market in a fox
mask. Warden MARA has seen that face, so her belief — a dotted ghost
still wearing your fox mask — is where she hunts. Two priced verbs
interlock: **F douse a lantern row (−$20 toll, relight in 5.0 s)**
opens a dark lane (seen 6%, wary cools 82% → 14%) while Tobin leaves
his post to relight it, and **E swap mask (−$15, 3 spare faces)**
inside that lane leaves MARA hunting the old face. Swap in lantern
light instead and you are seen 64% — the order is the game. Q throws
a firecracker (−$10 ×3) that moves her belief but raises Sef's wary.
Two steps: lift the satchel of 12 purses, then leave in a new face.

Every crossing is priced on signs in the scene before you commit:
**1 BANK 6 purses, seen 0%, keep $180 safe**, or **2 CARRY all 12
past MARA, seen 22%, $360 — caught loses the lot**, or **3
DOUSE+SWAP, −$35 combo, seen 6%, keep $325**. No free safe move.
Four named wardens with learnable timers: MARA hunts the old mask
(turns 1.4 s), Tobin relights doused rows (2.1 s), Sef listens for
firecrackers (0.8 s), Ines checks faces at stalls (1.4 s). A near
miss is recoverable: break into the dark lane and wary cools
82% → 14% in 6 s.

**480 levels (60 markets × 8 festival nights), 1,440 medals, 24 mask
kinds** — every count summed from the campaign data by
`tools/verify.mjs`, which also proves the interlock (a lit swap is
seen 64%, a dark swap 6%, belief keeps the old mask) and runs a
patience bot (douse, swap in the dark, cool, carry) through **all
480 levels unseen**, worst wary peak 82.0%.

Play: WASD/arrows move, Shift dash (loud), E swap mask, F douse row,
Q firecracker, 1 BANK, 2 CARRY, 3 DOUSE+SWAP, R retry, N next level.
Serve the folder and open `game/index.html` in a desktop browser; no
network, no build. Verify with `node tools/verify.mjs`; re-render
the judge screenshots with `python3 tools/render-screenshots.py`.
