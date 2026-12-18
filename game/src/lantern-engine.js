// THE LANTERN MARKET MASKS — playable engine. WASD/arrows move,
// Shift dash (loud), E swap mask -$15, F douse row -$20, Q firecracker
// -$10, 1 BANK / 2 CARRY / 3 DOUSE+SWAP at the satchel, R retry,
// N next level. Two steps: lift the satchel of 12 purses, then leave
// wearing a face Mara has never seen.
import { LEVELS, COUNTS } from "./campaign-data.js";
import { swapMask } from "./mask-swap.js";
import { douseRow, tickRows } from "./lantern-rows.js";
import { updateBelief, firecracker } from "./belief-face.js";
import { MOVES, settle, grade } from "./market-economy.js";
import { makeWardens, tickWardens } from "./warden-patrols.js";
import { almanacLines } from "./codex-almanac.js";

const cv = document.getElementById("game"), ctx = cv.getContext("2d");
const W = 1024, H = 640; cv.width = W; cv.height = H;
let levelIndex = 0, state = null;
const keys = {};
addEventListener("keydown", e => { keys[e.key.toLowerCase()] = true; act(e.key.toLowerCase()); });
addEventListener("keyup", e => keys[e.key.toLowerCase()] = false);

function newLevel(i){
  const level = LEVELS[i % LEVELS.length];
  state = { level, x:120, y:520, cash:60, wary:82, seen:38, caught:false,
    face:"fox", spares:["crane","cat","owl"], masksLeft:3, crackers:3,
    belief:{x:640,y:300,face:"fox",age:0}, doused:null, inDousedRow:false,
    tobinAway:0, purses:0, pursesBanked:0, flash:"", done:false,
    mara:{x:760,y:210}, wardens:makeWardens(level) };
  state.mara = state.wardens[0];
}
function act(k){
  if (!state || state.done && k!=="n" && k!=="r") return;
  if (k==="e") state.flash = swapMask(state).note || state.flash;
  if (k==="f") state.flash = douseRow(state, 1).note || state.flash;
  if (k==="q") state.flash = firecracker(state, 200+Math.random()*600, 160+Math.random()*300).note || state.flash;
  if (["1","2","3"].includes(k) && state.purses>=12){
    const move = MOVES[Number(k)-1];
    if (move.name==="DOUSE+SWAP"){ douseRow(state,1); swapMask(state); }
    const r = settle(state, move);
    state.caught = r.caught; state.done = true;
    state.flash = grade(state) + ` · cash $${state.cash}`;
  }
  if (k==="r") newLevel(levelIndex);
  if (k==="n"){ levelIndex++; newLevel(levelIndex); }
}
function tick(dt){
  if (!state || state.done) return;
  const sp = (keys["shift"] ? 230 : 130) * dt;
  if (keys["a"]||keys["arrowleft"]) state.x -= sp;
  if (keys["d"]||keys["arrowright"]) state.x += sp;
  if (keys["w"]||keys["arrowup"]) state.y -= sp;
  if (keys["s"]||keys["arrowdown"]) state.y += sp;
  state.x = Math.max(20, Math.min(W-20, state.x));
  state.y = Math.max(90, Math.min(H-70, state.y));
  if (keys["shift"]) state.wary = Math.min(100, state.wary + dt*9); // dash is loud
  state.inDousedRow = !!(state.doused && state.y>300 && state.y<430);
  if (state.purses<12 && Math.hypot(state.x-880, state.y-140)<46) state.purses = 12;
  tickRows(state, dt); tickWardens(state, dt); updateBelief(state, dt);
  if (state.caught){ state.done = true; state.flash = grade(state); }
}
function draw(){
  const s = state; if (!s) return;
  ctx.fillStyle = "#2b1d3a"; ctx.fillRect(0,0,W,H);
  ctx.fillStyle = "#f7e3b8"; ctx.fillRect(0,120,W,H-190); // market floor
  // lantern strings
  for (let r=0;r<3;r++) for (let i=0;i<14;i++){
    const x=40+i*72, y=150+r*130+Math.sin(i)*8;
    const dark = s.doused && r===1;
    ctx.fillStyle = dark ? "#5a4a6a" : ["#ffcf5c","#ff8a5c","#ffd9ec"][i%3];
    ctx.beginPath(); ctx.ellipse(x,y,15,19,0,0,7); ctx.fill();
  }
  if (s.doused){ ctx.fillStyle="rgba(20,16,48,0.55)"; ctx.fillRect(0,300,W,130);
    ctx.fillStyle="#fff"; ctx.font="bold 22px sans-serif";
    ctx.fillText(`DARK LANE seen 6% · relight ${s.doused.relightIn.toFixed(1)}s`, 30, 330); }
  // stalls
  for (let i=0;i<6;i++){ ctx.fillStyle=["#c94f6d","#2e8b8b","#e0a458"][i%3];
    ctx.fillRect(60+i*160, 440, 120, 54); ctx.fillStyle="#fff";
    ctx.font="bold 15px sans-serif"; ctx.fillText("STALL "+(i+1), 78+i*160, 472); }
  // warden cones + names
  for (const w of s.wardens){
    ctx.fillStyle="rgba(255,60,60,0.30)"; ctx.beginPath(); ctx.moveTo(w.x,w.y);
    ctx.arc(w.x,w.y,300,w.angle-0.42,w.angle+0.42); ctx.closePath(); ctx.fill();
    ctx.fillStyle="#7a1f2b"; ctx.beginPath(); ctx.arc(w.x,w.y,17,0,7); ctx.fill();
    ctx.fillStyle="#fff"; ctx.font="bold 16px sans-serif";
    ctx.fillText(`${w.name} ${w.turn}s`, w.x-34, w.y-26);
  }
  // belief ghost in the old mask
  if (s.belief){ ctx.strokeStyle="#fff"; ctx.setLineDash([6,6]);
    ctx.beginPath(); ctx.arc(s.belief.x,s.belief.y,24,0,7); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle="#fff"; ctx.font="bold 17px sans-serif";
    ctx.fillText(`MARA thinks: HERE (${s.belief.face} mask)`, s.belief.x-110, s.belief.y-36); }
  // player in current face + satchel
  ctx.fillStyle="#14532d"; ctx.beginPath(); ctx.arc(s.x,s.y,19,0,7); ctx.fill();
  ctx.fillStyle="#fff"; ctx.font="bold 17px sans-serif";
  ctx.fillText(`YOU · ${s.face} mask · seen ${s.seen}%`, s.x-80, s.y-30);
  ctx.fillStyle="#8a5a2b"; ctx.fillRect(856,116,52,40);
  ctx.fillStyle="#fff"; ctx.fillText("12 purses", 842, 108);
  // headline + priced signs + footer: one big readable board
  ctx.fillStyle="#1d1230"; ctx.fillRect(0,0,W,86);
  ctx.fillStyle="#ffe9a8"; ctx.font="bold 30px sans-serif";
  ctx.fillText("DOUSE THE ROW, SWAP THE MASK — MARA HUNTS THE OLD FACE", 24, 40);
  ctx.font="bold 19px sans-serif"; ctx.fillStyle="#fff";
  ctx.fillText("1 BANK 6 seen 0% keep $180   2 CARRY 12 past MARA seen 22% $360 caught=lose all   3 DOUSE+SWAP -$35 seen 6%", 24, 72);
  ctx.fillStyle="#1d1230"; ctx.fillRect(0,H-52,W,52);
  ctx.fillStyle="#ffe9a8"; ctx.font="bold 18px sans-serif";
  ctx.fillText(`${COUNTS.levels} levels · ${COUNTS.medals} medals · ${COUNTS.masks} masks · wary ${Math.round(s.wary)}% · cash $${s.cash} · E swap -$15 · F douse -$20 · Q cracker -$10`, 24, H-20);
  if (s.flash){ ctx.fillStyle="#fff"; ctx.font="bold 22px sans-serif"; ctx.fillText(s.flash, 24, 112); }
}
newLevel(0);
let last = performance.now();
(function frame(now){ const dt=Math.min(0.05,(now-last)/1000); last=now;
  tick(dt); draw(); requestAnimationFrame(frame); })(last);
console.log(almanacLines().join("\n"));
