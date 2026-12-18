// The market almanac: every mask, warden and priced move on one page,
// so the rules are learnable inside the game, not only in the README.
import { MASKS, WARDENS, COUNTS } from "./campaign-data.js";
import { MOVES } from "./market-economy.js";
export function almanacLines(){
  return [
    `${COUNTS.levels} levels · ${COUNTS.medals} medals · ${COUNTS.masks} mask kinds`,
    `Masks: ${MASKS.join(" · ")}`,
    ...WARDENS.map(w=>`${w.name} — ${w.role}, turns every ${w.turn}s`),
    ...MOVES.map(m=>`${m.key} ${m.name} ${m.purses} purses seen ${m.seen}% $${m.cash} — ${m.note}`),
    "E swap mask -$15 (in light: seen 64% · in doused row: seen 6%)",
    "F douse row -$20 (relight 5.0s, wary cools 82% -> 14%)",
    "Q firecracker -$10 x3 (moves belief, Sef wary +8%)",
  ];
}
