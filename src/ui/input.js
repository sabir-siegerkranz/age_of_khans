'use strict';
// ===================== THE POINTER AND THE KEYS =====================
// the screens of government: [action, label, key, second key, what it is]. F5 cannot be taken from every browser, so the digits do the same.
const STATE_KEYS = [['realm', 'Realm', 'F1', 'Digit1', 'Treasury, taxes and provinces'], ['court', 'Court', 'F2', 'Digit2', 'Family, courtiers, estates and patronage'], ['diplo', 'Diplomacy', 'F3', 'Digit3', 'Other realms, treaties and secret work'], ['tech', 'Knowledge', 'F4', 'Digit4', 'What our scribes study'], ['chron', 'Chronicle', 'F5', 'Digit5', 'Deeds, annals and the ranking of the powers']];
function initInput() {
  let drag = null, moved = false, lastCell = -1;
  const sxy = e => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  cv.addEventListener('pointerdown', e => { const [sx, sy] = sxy(e), g = pickGround(sx, sy) || pickPlane(sx, sy, 0); drag = { x: e.clientX, y: e.clientY, b: e.button, rot: e.button === 2 || e.shiftKey, yaw: V.yaw, g, gy: g ? gAt(g[0], g[1]) : 0 }; moved = false; cv.setPointerCapture(e.pointerId); });
  cv.addEventListener('pointermove', e => {
    const [sx, sy] = sxy(e), tip = $('tip');
    if (drag) {
      const dx = e.clientX - drag.x, dy = e.clientY - drag.y; if (Math.abs(dx) + Math.abs(dy) > 4) moved = true; if (!moved) return; tipHide();
      if (drag.rot) V.yaw = drag.yaw - dx * .006; else if (drag.g) { const p = pickPlane(sx, sy, drag.gy); if (p) { V.tx += drag.g[0] - p[0]; V.tz += drag.g[1] - p[1]; clampView(); } }
      camUpdate(); reqDraw(); return;
    }
    if (G && MN.scr === 'pick') { const wp = pickGround(sx, sy), p = wp ? provAt(wp[0], wp[1]) : -1, o = p >= 0 ? G.prov[p].o : 'ind', ok = o !== 'ind' && !NONPLAY[o]; cv.style.cursor = ok ? 'pointer' : ''; if (p < 0) { tipHide(); return; } tipSay(cv, () => { tip.innerHTML = o === 'ind' ? 'A free district' : `<b>${esc(fname(o))}</b><br>${ok ? esc(RULERS[o][0]) : 'Not playable'}`; tip.style.display = 'block'; placeTip(e.clientX, e.clientY); }); return; }
    if (!G || !started) return; cv.style.cursor = ''; const a = armyHit(sx, sy), hA = a ? a.id : null; if (hA !== V.hovA) { V.hovA = hA; reqDraw(); } const hc = a ? -1 : cityHit(sx, sy), wp = pickGround(sx, sy), p = hc >= 0 ? hc : wp ? provAt(wp[0], wp[1]) : -1, me = G.player;
    { const hp = a ? -1 : p; if (hp !== V.hov) { V.hov = hp; reqDraw(); } }
    // preview of the march
    const ar = V.army && G.armies[V.army];
    if (GOAL) lastCell = -1; // the road to the goal stays while its slip is open
    else if (ar && ar.f === me && ar.mp >= 6 && !anims[ar.id] && !besiegedInside(ar) && (wp || hc >= 0 || a)) {
      const tx = a && a.id !== ar.id ? a.x : hc >= 0 ? W.P[hc].x : wp[0], ty = a && a.id !== ar.id ? a.y : hc >= 0 ? W.P[hc].y : wp[1], tc = cellAt(tx, ty);
      if (tc !== lastCell) {
        lastCell = tc; V.path = null; const tp = MV.cprov[tc];
        if (tp !== 0xFFFF && canEnter(me, tp) && !(a && a.id === ar.id)) { const cells = astar(cellAt(ar.x, ar.y), tc, okMask(me), 50000); if (cells) { let cost = 0, n = 0; const cc = MV.ccost, cw = MV.cw; for (let i = 1; i < cells.length; i++) { const c0 = cells[i - 1], c1 = cells[i], dg = (c0 % cw !== c1 % cw) && (((c0 / cw) | 0) !== ((c1 / cw) | 0)); cost += (dg ? CS * 1.414 : CS) * (cc[c0] + cc[c1]) * .5; if (cost <= ar.mp) n = i; } V.path = { cells, n, foe: a ? a.id : null, hostile: !!(a && atWar(a.f, me)) || (hc >= 0 && hostileTo(me, hc)), seasons: Math.max(1, Math.ceil(cost / armyMP(ar))) }; } }
        reqDraw();
      }
    } else if (V.path) { V.path = null; lastCell = -1; reqDraw(); }
    const hv = a || hc >= 0 ? -1 : villHit(sx, sy);
    if (V.hush) { if (Math.hypot(e.clientX - V.hush[0], e.clientY - V.hush[1]) < 40) return; V.hush = null; } // an order was given here: the map stays clear until he points elsewhere
    if (a && anims[a.id]) { tipHide(); return; } // it would stay behind when the army has gone
    if (!a && p < 0) { tipHide(); return; }
    const say = h => tipSay(cv, () => { tip.innerHTML = h; if (tip.style.display !== 'block') { placeTip.was = 0; tip.style.display = 'block'; } placeTip(e.clientX, e.clientY, 1); });
    if (!a && !provSeen(p)) { const o = landKnown(p) && landOwner(p); say(o ? `<b>${W.P[p].name}</b><br>${o === 'ind' ? 'A free district' : fl(o)}<br>${TER_NAME[W.P[p].ter]}, ${RES[W.P[p].res][0]}<br><span class="dim">As we last saw it. No eyes of ours are there now.</span>${ar && ar.f === me ? marchWord(ar, p, hc) : ''}` : '<span class="dim">These lands are unknown to us.</span>'); return; }
    if (a) { const know = armyKnown(a), g = know && a.gen && G.chars[a.gen]; // of a stranger's army no more is told than its cloth tells
      say(`<b>The army of ${esc(theRealm(a.f))}</b><br>${menSaid(a)} men${know ? ` in ${a.units.length} unit${a.units.length > 1 ? 's' : ''}` : ''}${g ? '<br>' + esc(g.n) + ', command ' + cst(g, 'cmd') : ''}${a.f === me ? '<br>Movement left: ' + r0(a.mp) + (ar && ar.f === me && ar.id !== a.id ? '<br><span class="good">Right-click: the selected army marches here and joins (up to ' + ARMY_MAX + ' units)</span>' : '') : atWar(a.f, me) ? '<br><span class="bad">Enemy</span>' + (ar && ar.f === me && a.p != null ? marchWord(ar, a.p, -1) : '') : ''}`); return; }
    if (hv >= 0) { const v = W.vill[hv], st = G.vill[hv]; say(`<b>${esc(v.name)}</b><br>${fl(G.prov[v.p].o)}<br>${v.real ? VILL_NAME[v.res][0].toUpperCase() + VILL_NAME[v.res].slice(1) : RES[v.res][0]}, level ${st.l}${st.d ? ', <span class="bad">burnt</span>' : ', +' + villOut(hv).toFixed(1) + ' gold'}${ar && ar.f === me ? marchWord(ar, v.p, -1) : ''}`); return; }
    const s = G.prov[p];
    say(`<b>${hc >= 0 ? W.P[p].name : 'District of ' + W.P[p].name}</b><br>${fl(s.o)}<br>${TER_NAME[W.P[p].ter]}, ${RES[W.P[p].res][0]}<br>${bigNum(r0(s.pop) * 1000)} people${s.b.fort ? ', ' + BUILD.fort.n[s.b.fort - 1] : ''}${razedShare(p) ? '<br><span class="bad">Villages burnt</span>' : ''}${s.siege ? '<br><span class="bad">Besieged by ' + esc(fname(s.siege.f)) + '</span>' : ''}${ar && ar.f === me ? marchWord(ar, p, hc) : '<br><span class="dim">Click: ' + (s.o === me ? 'manage this province' : s.o === 'ind' ? 'look at this district' : 'diplomacy with ' + esc(fname(s.o))) + '</span>'}`);
  });
  cv.addEventListener('pointerleave', () => { tipHide(); lastCell = -1; if (V.hov !== -1 || V.path && !GOAL) { V.hov = -1; if (!GOAL) V.path = null; reqDraw(); } }); // a road is drawn only while he points at it, or while the slip of its goal is open
  cv.addEventListener('pointerup', e => {
    const d = drag; drag = null; if (!d || moved || !G || G.over) return; const [sx, sy] = sxy(e), me = G.player;
    if (!started) { if (MN.scr === 'pick') { const wp = pickGround(sx, sy), p = wp ? provAt(wp[0], wp[1]) : -1, o = p >= 0 ? G.prov[p].o : 'ind'; if (o !== 'ind' && !NONPLAY[o]) A.pick(o); } return; }
    const ha = armyHit(sx, sy), hc = ha ? -1 : cityHit(sx, sy), wp = pickGround(sx, sy), p = hc >= 0 ? hc : wp ? provAt(wp[0], wp[1]) : -1, ar = V.army && G.armies[V.army], own = ar && ar.f === me, right = d.b === 2 || e.ctrlKey, way = V.path;
    V.path = null; lastCell = -1;
    const hv = ha || hc >= 0 ? -1 : villHit(sx, sy);
    if (right) { // orders are given with the right button only (two-finger tap on a trackpad)
      if (!own) return;
      const to = ha ? ha.id !== ar.id && { army: ha.id } : hv >= 0 ? { x: W.vill[hv].x, y: W.vill[hv].y, vill: hv } : hc >= 0 ? hc !== ar.city && { city: hc } : p >= 0 && wp && { x: wp[0], y: wp[1] }; // onto one of ours: join; onto an enemy: attack
      if (to) { tipHide(); V.hush = [e.clientX, e.clientY]; V.way = way && way.seasons; order(ar, to); if (GOAL && !V.path) { V.path = way; reqDraw(); } } return;
    }
    if (GOAL) { osOff(); return; }
    if (ha && ha.f === me) { V.army = V.army === ha.id ? null : ha.id; V.sel = null; V.vill = null; refresh(); return; }
    if (ha) { V.army = ha.id; V.sel = null; V.vill = null; refresh(); return; }
    if (V.army) { if (own && G.flags.first && !G.flags.marchSaid) { G.flags.marchSaid = 1; toast('The army is let go. A right click would send it here.'); } V.army = null; V.reachKey = null; refresh(); return; } // with an army in hand a plain click on the land only lets it go; the next click opens the land
    if (p < 0 && hv < 0 || p >= 0 && !provSeen(p)) { openPlace(hc >= 0 ? [W.P[hc].x, W.P[hc].y] : wp); return; }
    landClick(p, hv);
  });
  cv.addEventListener('contextmenu', e => e.preventDefault());
  const zoom = (e, nd) => { const [sx, sy] = sxy(e), g0 = pickGround(sx, sy); V.dist = clamp(nd, 9, 1900); camUpdate(); if (g0) { const g1 = pickPlane(sx, sy, gAt(g0[0], g0[1])); if (g1) { V.tx += g0[0] - g1[0]; V.tz += g0[1] - g1[1]; clampView(); } } reqDraw(); };
  cv.addEventListener('wheel', e => { e.preventDefault(); zoom(e, V.dist * Math.exp(e.deltaY * (e.ctrlKey ? .012 : .0022))); }, { passive: false });
  let gz = 1; cv.addEventListener('gesturestart', e => { e.preventDefault(); gz = V.dist; }); cv.addEventListener('gesturechange', e => { e.preventDefault(); zoom(e, gz / e.scale); });
  window.addEventListener('resize', resize);
  window.addEventListener('pagehide', () => { if (started && G && G.player && !G.over && $('busy').style.display !== 'flex' && ($('modal').style.display !== 'flex' || modalCloseable)) save('auto'); }); // a closed tab loses nothing; an event waiting for its answer is kept as it was at the start of the season
  for (const t of ['pointerdown', 'keydown', 'wheel']) addEventListener(t, () => { tipStop(); tipSeen = -1e9; }, { capture: true, passive: true }); // a deed is done: the tip he was waiting for is not wanted any more
  addEventListener('animationend', e => { if (e.animationName === 'krise') e.target.classList.add('k-up'); }); // it has risen: the open letter is put back at every redrawing and must not rise again
  let tipEl = null; const tipOf = tipFrom = e => { const el = e.target.closest && e.target.closest('[data-tip],[data-tipf]'), tip = $('tip'); if (!el) { tipEl = null; if (e.currentTarget !== cv) tipHide(); return; }
    tipSay(el, () => { if (el !== tipEl || tip.style.display === 'none') { const tf = el.getAttribute('data-tipf'); tip.innerHTML = typo(tf ? liveTip(tf) : el.getAttribute('data-tip')); tipEl = el; } tip.style.display = 'block'; if (el.classList.contains('man')) { const r = el.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight; tip.style.left = (r.right + 6 + w <= innerWidth - 6 ? r.right + 6 : r.left - w - 6) + 'px'; tip.style.top = clamp(r.top, 6, Math.max(6, innerHeight - h - 6)) + 'px'; } else placeTip(e.clientX, e.clientY); }); };
  for (const id of ['top', 'hud', 'armyw', 'panel', 'modal', 'oslip']) { $(id).addEventListener('mousemove', tipOf); $(id).addEventListener('mouseleave', () => { tipHide(); }); }
  const mini = $('mini'), mj = e => { const r = mini.getBoundingClientRect(); centerAt((e.clientX - r.left) / r.width * MAP.W, (e.clientY - r.top) / r.height * MAP.H); };
  mini.addEventListener('pointerdown', e => { mini.setPointerCapture(e.pointerId); mini._d = 1; mj(e); }); mini.addEventListener('pointermove', e => { if (mini._d) mj(e); }); mini.addEventListener('pointerup', () => { mini._d = 0; });
  window.addEventListener('keydown', e => {
    if (!started) { if (e.key === 'Escape') { if ($('modal').style.display === 'flex') closeModal(); else if (MN.scr === 'pick') showMenu('main'); } else if (e.code === 'Enter' && MN.scr === 'pick' && $('modal').style.display !== 'flex' && e.target.tagName !== 'BUTTON') A.start(); return; }
    if (e.key === 'Escape') { // always: back to the plain map
      e.preventDefault(); if (document.activeElement && document.activeElement !== document.body) document.activeElement.blur(); tipHide();
      if ($('modal').style.display === 'flex') { if (modalCloseable) { closeModal(); pump(); } return; }
      if (GOAL) { osOff(); return; } if (document.querySelector('.k-letter')) { slipOff(); return; } if (V.alist) { V.alist = false; refresh(); return; }
      if (!V.army && V.sel == null && V.vill == null && !V.place && !V.path) { A.menu(); return; }
      V.army = null; V.sel = null; V.vill = null; V.place = null; V.path = null; V.reachKey = null; refresh(); return;
    }
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'SELECT' || e.target.tagName === 'TEXTAREA') return;
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    // the physical key is read, not the letter: the same keys work on any keyboard layout
    const c = e.code, st8 = STATE_KEYS.find(k => k[2] === c || k[3] === c), open = $('modal').style.display === 'flex';
    if (open && taleKey(e)) { e.preventDefault(); return; }
    if (st8) { e.preventDefault(); if (open && !modalCloseable) return; if (open && modal.kind === st8[0]) { closeModal(); pump(); return; } A[st8[0]](); return; }
    if (open) return;
    const st = V.dist * .14, cs = Math.cos(V.yaw), sn = Math.sin(V.yaw), pan = (r, f) => { V.tx += cs * r - sn * f; V.tz += -sn * r - cs * f; clampView(); reqDraw(); };
    const md = MODES.find(m => m[2] === c);
    if (md) A.mode(md[0]);
    else if (c === 'Enter' || c === 'NumpadEnter') { if (!e.repeat) A.endTurn(); }
    else if (c === 'ArrowLeft') pan(-st, 0); else if (c === 'ArrowRight') pan(st, 0); else if (c === 'ArrowUp') pan(0, st); else if (c === 'ArrowDown') pan(0, -st);
    else if (c === 'Comma' || c === 'BracketLeft') { V.yaw -= .2; reqDraw(); } else if (c === 'Period' || c === 'BracketRight') { V.yaw += .2; reqDraw(); } else if (c === 'KeyN') { V.yaw = 0; reqDraw(); }
    else if (c === 'Equal' || c === 'NumpadAdd') { V.dist = Math.max(9, V.dist / 1.25); reqDraw(); } else if (c === 'Minus' || c === 'NumpadSubtract') { V.dist = Math.min(1900, V.dist * 1.25); reqDraw(); }
    else if (c === 'Space') { const as = armiesOf(G.player).filter(a => a.mp >= 6 && !a.join), i = as.findIndex(a => a.id === V.army), a = as[(i + 1) % as.length]; if (a) A.selArmy(a.id); e.preventDefault(); }
    else if (c === 'Slash' || c === 'KeyH') { A.help(); e.preventDefault(); }
  });
}
// a plain click anywhere on the land: our own province opens its management, a foreign realm its diplomacy, a free district its card; water, empty country and the haze the slip of the place (place.js)
function landClick(p, hv) {
  const me = G.player; if (hv >= 0) p = W.vill[hv].p;
  const o = G.prov[p].o; V.vill = hv >= 0 ? hv : null;
  if (o === me || o === 'ind') { V.sel = p; refresh(); if (hv >= 0) setTimeout(() => { const e = document.querySelector('#panel .vrow.on'); if (e) e.scrollIntoView({ block: 'nearest' }); }, 0); return; }
  V.sel = p; refresh(); A.diplo(o, p);
}
// what a right click here would do with the army in hand
function marchWord(ar, p, hc) {
  const say = (t, c) => `<br><span class="${c}">${t}</span>`; if (GOAL || hc >= 0 && ar.city === hc || besiegedInside(ar)) return '';
  if (!canEnter(G.player, p)) return say('At peace with us: our army may not march in.', 'dim');
  if (ar.mp < 6) return say('Right-click: march here when the season turns', 'good'); if (!V.path) return '';
  const n = V.path.seasons; return say(`Right-click: ${V.path.hostile ? 'attack' : 'march here'}, ${n} season${n > 1 ? 's' : ''}`, 'good');
}
A.selProv = p => { closeModal(); if (!provSeen(p)) { V.vill = V.sel = V.army = V.place = null; center(p); if (landKnown(p)) openPlace([W.P[p].x, W.P[p].y]); else { refresh(); toast('These lands are unknown to us.'); } return; } V.vill = null; V.sel = p; V.army = null; center(p); refresh(); };
A.desel = () => { osOff(); V.army = null; V.sel = null; V.vill = null; V.place = null; V.path = null; V.reachKey = null; refresh(); };
