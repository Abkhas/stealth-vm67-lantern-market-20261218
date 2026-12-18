// Mara's belief: a dotted ghost wearing the OLD mask where she last
// saw that face, plus her dashed memory route to it. Firecrackers
// (Q, -$10, x3) move the belief; they do not erase it.
export const FIRECRACKER_PRICE = 10;
export function updateBelief(state, dt){
  if (!state.belief) return;
  state.belief.age += dt;
  // Mara walks her memory route toward the ghost; arriving clears it
  const dx = state.belief.x-state.mara.x, dy = state.belief.y-state.mara.y;
  const d = Math.hypot(dx,dy);
  if (d>4){ state.mara.x += dx/d*dt*46; state.mara.y += dy/d*dt*46; }
  else if (state.belief.age>1.2){ state.belief=null; state.wary=Math.max(14,state.wary-20); }
}
export function firecracker(state, x, y){
  if (state.crackers<=0 || state.cash<FIRECRACKER_PRICE) return {ok:false};
  state.crackers--; state.cash -= FIRECRACKER_PRICE;
  state.belief = { x, y, face: state.face, age: 0 }; // noise, same face
  state.wary = Math.min(100, state.wary+8); // Sef hears it: priced noise
  return {ok:true, note:"belief moved to the bang — Sef wary +8%"};
}
