// Verb two: DOUSE A ROW (F, -$20 toll to the lamplighter, relight
// timer 5.0s drawn as a ring on the row). A doused row is a dark lane:
// seen 6%, wary cools 82% -> 14%. Tobin walks over to relight it, so
// the lane is a window, not a wall. Dousing without swapping wastes
// the window; swapping without dousing is seen. Use both, in order.
export const DOUSE_TOLL = 20, RELIGHT_SECONDS = 5.0;
export function douseRow(state, row){
  if (state.cash<DOUSE_TOLL) return {ok:false,why:"cannot pay the lamplighter"};
  if (state.doused && state.doused.row===row) return {ok:false,why:"already dark"};
  state.cash -= DOUSE_TOLL;
  state.doused = { row, relightIn: RELIGHT_SECONDS };
  state.inDousedRow = true; state.seen = 6;
  // Tobin leaves his post to relight: his cone swings away for 5s
  state.tobinAway = RELIGHT_SECONDS;
  return {ok:true, note:"row doused — dark lane open, Tobin coming to relight in 5.0s"};
}
export function tickRows(state, dt){
  if (!state.doused) return;
  state.doused.relightIn -= dt;
  if (state.inDousedRow) state.wary = Math.max(14, state.wary - dt*11.3); // 82->14 in 6s
  if (state.doused.relightIn<=0){
    state.doused = null; state.inDousedRow = false; state.seen = 38;
    state.flash = "RELIT — the lane is bright again";
  }
  if (state.tobinAway>0) state.tobinAway -= dt;
}
