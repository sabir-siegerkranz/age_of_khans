'use strict';
// ===================== A PLACE THAT IS NO ONE'S PROVINCE =====================
// a click on water, on empty country, past the edge of the map or into the haze opens a slip too: what the place is and which towns lie by it.
// Of the haze it tells nothing: only how far it lies from what we know.
const PLACES = {
  caspian: ['The Caspian Sea', 'No army crosses it. A town on its shore may raise a wharf and trade by sea.'],
  blacksea: ['The Black Sea', 'No army crosses it. A town on its shore may raise a wharf and trade by sea.'],
  lake: ['A lake', 'No army crosses the water: it goes round by the shore.'],
  waste: ['Empty country', 'No town pays here and no ruler is counted. Our armies do not march into it.'],
  edge: ['The edge of our map', 'What lies further does not enter into our affairs.'],
  memory: ['', 'No eyes of ours are there now. What is written here is as we last saw it.'],
  unknown: ['Unknown lands', 'We do not know who holds them. We see our own lands and those next to them, every land of the states beside us and of our friends, and the country round our armies.'],
};
function placeAt(wp) { // what lies under a point of the ground that gave no province, or a hidden one
  if (!wp || wp[0] < 0 || wp[1] < 0 || wp[0] >= MAP.W || wp[1] >= MAP.H) return { k: 'edge', n: PLACES.edge[0] };
  const [x, y] = wp, id = W.grid[(y | 0) * MAP.W + (x | 0)], k = id === SEA ? 'caspian' : id === BSEA ? 'blacksea' : id === LAKE ? 'lake' : id === WASTE ? 'waste' : 'unknown';
  if (k === 'unknown' && landKnown(id)) return { k: 'memory', n: W.P[id].name, p: id };
  const far = L => Math.hypot((x - LX(L[0])) / (LX(L[0] + L[2]) - LX(L[0])), (y - LY(L[1])) / (LY(L[1] - L[3]) - LY(L[1])));
  return { k, n: k === 'lake' ? 'Lake ' + LAKES.reduce((a, b) => far(b) < far(a) ? b : a)[4] : PLACES[k][0] };
}
const sideOf = (dx, dy) => ['east', 'south-east', 'south', 'south-west', 'west', 'north-west', 'north', 'north-east'][Math.round(Math.atan2(dy, dx) / (Math.PI / 4)) & 7];
function placeHtml(o) {
  const me = G.player, sea = o.k === 'caspian' ? 1 : o.k === 'blacksea' ? 2 : 0, d = P => Math.hypot(P.x - o.x, P.y - o.y);
  if (o.k === 'memory') { const P = W.P[o.p], f = landOwner(o.p);
    return `<div class="k-slip k-town k-place"><div class="k-tname"><span class="t">${esc(o.n)}</span><small class="dim">${f === 'ind' ? 'a free district' : f === me ? 'ours' : esc(fname(f))}</small></div><div>${PLACES.memory[1]}</div><hr>${kLed('Ground', TER_NAME[P.ter])}${kLed('It gives', RES[P.res][0])}${f !== 'ind' && f !== me && alive(f) ? `<button class="k-row k-pick" onclick="A.diplo('${f}')"><span>Diplomacy</span><b>${esc(fname(f))}</b></button>` : ''}</div>`; }
  let near = W.P.filter(P => landKnown(P.id) && (!sea || P.coast & sea)); if (!near.length) near = W.P.filter(P => landKnown(P.id));
  near = near.sort((a, b) => d(a) - d(b)).slice(0, o.k === 'unknown' ? 2 : 3);
  const who = P => { const f = landOwner(P.id); return f === me ? 'ours' : f === 'ind' ? 'free' : esc(fname(f)); };
  const head = o.k === 'unknown' ? `They lie to the ${sideOf(o.x - near[0].x, o.y - near[0].y)} of ${esc(near[0].name)}.` : '';
  return `<div class="k-slip k-town k-place"><div class="k-tname"><span class="t">${esc(o.n)}</span></div><div>${PLACES[o.k][1]}</div>${head ? `<div>${head}</div>` : ''}<hr><div class="dim">${sea ? 'Towns on its shore' : o.k === 'unknown' ? 'The nearest towns we know' : 'The nearest towns'}</div>${near.map(P => `<button class="k-row k-pick" onclick="A.selProv(${P.id})"><span>${esc(P.name)}</span><b>${who(P)}</b></button>`).join('')}</div>`;
}
// the same place clicked again puts the slip away
function openPlace(wp) {
  const o = placeAt(wp), was = V.place; V.sel = null; V.vill = null; const xy = wp || [V.tx, V.tz];
  V.place = was && was.g === G && was.n === o.n ? null : { ...o, x: xy[0], y: xy[1], g: G }; refresh();
}
