// Every crossing is priced on signs in the scene before you commit.
// No free safe move: banking is safe but small, carrying doubles the
// money at seen 22%, and the douse+swap combo costs $35 to cross at
// seen 6%. Caught while carrying loses the lot.
export const MOVES = [
  { key:"1", name:"BANK", purses:6, seen:0, cash:180, note:"keep $180 safe" },
  { key:"2", name:"CARRY", purses:12, seen:22, cash:360, note:"past MARA — caught loses all" },
  { key:"3", name:"DOUSE+SWAP", purses:12, seen:6, cash:325, note:"-$35 combo, dark lane, new face" },
];
export function settle(state, move){
  if (move.name==="CARRY" && state.wary>=82) return {caught:true, cash:0};
  state.cash += move.cash; state.pursesBanked = move.purses;
  return {caught:false, cash:move.cash};
}
export function grade(state){
  if (state.caught) return "CAUGHT — the old mask gave you away";
  if (state.wary<=14 && state.pursesBanked===12) return "UNSEEN — S grade, new face, full satchel";
  if (state.pursesBanked===12) return "GHOSTED — A grade";
  return "BANKED — B grade, safe and small";
}
