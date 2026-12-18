// Verb one: SWAP MASK (E, -$15, 3 spare faces). Mara hunts the face
// she last saw, so the belief ghost keeps wearing your OLD mask.
// Swapping inside lantern light is itself seen; swapping inside a
// doused row is not. That interlock is the whole game.
export const MASK_PRICE = 15;
export function swapMask(state){
  if (state.masksLeft<=0) return {ok:false,why:"no spare faces"};
  if (state.cash<MASK_PRICE) return {ok:false,why:"cannot pay the mask seller"};
  const oldFace = state.face;
  state.face = state.spares.shift(); state.masksLeft--;
  state.cash -= MASK_PRICE;
  // belief stays glued to the old face at the swap point
  state.belief = { x:state.x, y:state.y, face:oldFace, age:0 };
  const inLight = !state.inDousedRow;
  if (inLight){ state.wary = Math.min(100, state.wary+34); state.seen = 64; }
  else { state.wary = Math.max(14, state.wary-46); state.seen = 6; }
  return {ok:true, oldFace, newFace:state.face, inLight,
    note: inLight ? "swapped in the light — Mara saw the change"
                  : "swapped in the dark — Mara still hunts the old face"};
}
