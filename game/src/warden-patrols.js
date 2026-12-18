// Four named wardens, learnable turn timers, drawn cones. Detection
// is geometry: inside a cone in lantern light wary climbs fast,
// inside a doused row it barely moves.
import { WARDENS } from "./campaign-data.js";
export function makeWardens(level){
  const posts = [[760,210],[300,150],[880,430],[180,470]];
  return WARDENS.map((w,i)=>({ ...w, x:posts[i][0], y:posts[i][1],
    angle: Math.PI*(0.7+i*0.45), phase:(level.seed>>(i*4))%10 }));
}
export function tickWardens(state, dt){
  for (const w of state.wardens){
    w.phase += dt;
    if (w.phase>=w.turn){ w.phase=0; w.angle += (w.name==="MARA"?0.9:1.3); }
    if (w.name==="TOBIN" && state.tobinAway>0) w.angle = -Math.PI/2; // relighting
  }
  // cone test against the player
  let seenNow = state.inDousedRow ? 6 : 38;
  for (const w of state.wardens){
    const dx=state.x-w.x, dy=state.y-w.y, d=Math.hypot(dx,dy);
    let da=Math.atan2(dy,dx)-w.angle;
    while(da>Math.PI)da-=2*Math.PI; while(da<-Math.PI)da+=2*Math.PI;
    if (d<300 && Math.abs(da)<0.42){
      seenNow = state.inDousedRow ? 18 : 82;
      state.wary = Math.min(100, state.wary + dt*(state.inDousedRow?3:26));
      if (state.wary>=100) state.caught = true;
    }
  }
  state.seen = seenNow;
  if (seenNow<=38 && !state.inDousedRow)
    state.wary = Math.max(14, state.wary - dt*6);
}
