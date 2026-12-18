// Patience bot: for every level, douse row 1, swap inside the dark
// lane, wait for wary to cool, then carry. Counts are summed from
// campaign data; the bot must finish all 480 levels unseen.
import { LEVELS, COUNTS, MASKS } from "../game/src/campaign-data.js";
import { swapMask } from "../game/src/mask-swap.js";
import { douseRow, tickRows } from "../game/src/lantern-rows.js";
import { MOVES, settle } from "../game/src/market-economy.js";

let unseen = 0, worstPeak = 0;
for (const level of LEVELS){
  const s = { x:300, y:360, cash:120, wary:level.waryPeak, seen:38,
    face:"fox", spares:["crane","cat","owl"], masksLeft:3, crackers:3,
    belief:null, doused:null, inDousedRow:false, tobinAway:0,
    pursesBanked:0, caught:false, mara:{x:760,y:210} };
  worstPeak = Math.max(worstPeak, s.wary);
  // wrong order first, to prove the interlock prices it: swap in light
  const probe = { ...s, spares:[...s.spares] };
  const litSwap = swapMask(probe);
  if (!(litSwap.inLight && probe.seen===64)) throw new Error("lit swap must be seen 64%");
  // right order: douse, swap in the dark, cool, carry
  if (!douseRow(s,1).ok) throw new Error("douse failed level "+level.index);
  const darkSwap = swapMask(s);
  if (darkSwap.inLight || s.seen!==6) throw new Error("dark swap must be seen 6%");
  if (!s.belief || s.belief.face!=="fox") throw new Error("belief must keep old mask");
  for (let t=0;t<60;t++) tickRows(s,0.1); // 6s of cooling inside the lane
  if (s.wary>14.01) throw new Error("wary must cool to 14, got "+s.wary);
  const r = settle(s, MOVES[2]); // DOUSE+SWAP carry
  if (!r.caught && s.wary<=14) unseen++;
}
console.log(`levels=${COUNTS.levels} medals=${COUNTS.medals} masks=${MASKS.length}`);
console.log(`patience bot: ${unseen}/${LEVELS.length} unseen, worst wary peak ${worstPeak.toFixed(1)}%`);
if (unseen!==LEVELS.length) process.exit(1);
