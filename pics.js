/* Draws every picture in the course from a short code, such as  boy*3  or  eat@past  or  pos:under .
   name          a picture in pics/            a+b    side by side          a>b a<b  a is more than b, a is less than b
   name*3        three of them                 !a     crossed out (not)     ?a    asked about
   near:a far:a  this one, that one over there
   a@past @now @fut @habit   when it happens   a@I @we @you @aap @he @they  who it belongs to or is about
   num: clk: cal: day: pos: pro: q: tag: txt:  numbers, clocks, days, places, people, question words, prices, writing */
'use strict';
window.Pics = (() => {
const C = { ink: '#12303a', teal: '#0c5a61', aqua: '#bfe3e1', pale: '#dff1ee', line: '#a9cfcd', gold: '#fdebc6', amber: '#e0a63c', brown: '#a8691d', rose: '#d9556f', white: '#fff' };
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const urNum = n => String(n).replace(/\d/g, d => '۰۱۲۳۴۵۶۷۸۹'[d]);
const NQ = (x, y, s, f, st = '') => `<path transform="translate(${x} ${y}) scale(${s / 200}) translate(-96 -98)" d="M92 197Q67 172 52 158Q37 145 26 136Q15 126 0 116V106Q7 95 20 79Q33 63 48 46Q64 30 77 17Q90 4 96 0H106Q147 26 170 47Q192 68 192 92Q192 117 164 145Q135 173 100 197Z" fill="${f}" ${st}/>`;
const svg = (b, c = '') => `<svg class="dr ${c}" viewBox="0 0 200 200" aria-hidden="true"><rect width="200" height="200" fill="${C.pale}"/>${b}</svg>`;

/* people */
const man = (x, y, k, hot, old) => {
  const f = hot ? C.teal : '#a7c4c5';
  return `<g transform="translate(${x} ${y}) scale(${k})">${hot ? `<circle cy="-14" r="58" fill="${C.gold}"/>` : ''}
  <path d="M-34 44V22a34 34 0 0 1 68 0v22z" fill="${f}"/><circle cy="-34" r="20" fill="${f}"/>
  ${old ? `<path d="M-19-28q0 34 19 38 19-4 19-38-8 8-19 8t-19-8z" fill="#fff" stroke="${f}" stroke-width="2"/><path d="M-20-39q1-22 20-22t20 22z" fill="#fff" stroke="${f}" stroke-width="3"/>` : ''}</g>`;
};
const bubble = (x, y, k = 1) => `<g transform="translate(${x} ${y}) scale(${k})"><path d="M-30-20h60a9 9 0 0 1 9 9v18a9 9 0 0 1-9 9h-34l-14 13v-13h-12a9 9 0 0 1-9-9v-18a9 9 0 0 1 9-9z" fill="#fff" stroke="${C.teal}" stroke-width="4" stroke-linejoin="round"/>${[-16, 0, 16].map(i => NQ(i, -2, 11, C.teal)).join('')}</g>`;
const PRO = {
  I: () => man(62, 142, 1, 1) + man(152, 150, .8) + bubble(76, 40),
  we: () => man(104, 142, .86, 1) + man(48, 146, .9, 1) + man(166, 156, .62) + bubble(66, 38),
  you: () => man(48, 146, .8) + man(140, 144, .95, 1) + bubble(56, 58, .85),
  aap: () => man(44, 152, .68) + man(138, 142, 1.08, 1, 1) + bubble(50, 72, .8),
  he: () => man(42, 158, .66) + man(100, 160, .6) + man(154, 108, .9, 1) + bubble(50, 84, .75),
  they: () => man(36, 162, .58) + man(82, 164, .52) + man(118, 104, .74, 1) + man(166, 106, .74, 1) + bubble(42, 96, .68),
};

/* a ball and a box */
const box = (x, y, s = 1, front = false) => `<g transform="translate(${x} ${y}) scale(${s})">${front ? '' : `<path d="M-42-34 0-46 42-34 0-22z" fill="#7d4f12"/>`}<path d="M-42-34 0-22V42L-42 28z" fill="#c98a35"/><path d="M42-34 0-22V42L42 28z" fill="${C.brown}"/></g>`;
const flaps = (x, y) => `<path d="M${x - 42} ${y - 34}l-18-12 40-12 22 12zM${x + 42} ${y - 34}l18-12-40-12-22 12z" fill="#e2b065"/>`;
const lid = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-42-34 0-46 42-34 0-22z" fill="#e2b065"/></g>`;
const ball = (x, y, r = 19) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${C.rose}"/><path d="M${x - r} ${y}a${r} ${r} 0 0 1 ${2 * r} 0M${x} ${y - r}a${r * 1.4} ${r * 1.4} 0 0 0 0 ${2 * r}" fill="none" stroke="#fff" stroke-width="3" opacity=".85"/>`;
const floor = y => `<path d="M14 ${y}H186" stroke="${C.line}" stroke-width="5" stroke-linecap="round"/>`;
const POS = {
  in: () => floor(166) + flaps(100, 124) + `<path d="M58 90 100 78l42 12-42 12z" fill="#7d4f12"/>` + ball(100, 84, 21) + box(100, 124, 1, true),
  on: () => floor(166) + box(100, 124) + lid(100, 124) + ball(100, 66),
  under: () => floor(176) + `<path d="M46 96v78M154 96v78" stroke="#7d4f12" stroke-width="9" stroke-linecap="round"/>` + `<path d="M34 98H166" stroke="#7d4f12" stroke-width="10" stroke-linecap="round"/>` + box(100, 64, .8) + lid(100, 64, .8) + ball(100, 154),
  behind: () => floor(166) + ball(128, 78, 25) + box(100, 124) + lid(100, 124),
  front: () => floor(166) + box(100, 112) + lid(100, 112) + ball(96, 154, 24),
  near: () => floor(166) + box(76, 124) + lid(76, 124) + ball(145, 146),
  far: () => floor(166) + box(42, 134, .7) + lid(42, 134, .7) + ball(176, 154, 12) + `<path d="M82 154H154" stroke="${C.teal}" stroke-width="4" stroke-dasharray="1 11" stroke-linecap="round"/>`,
  between: () => floor(166) + box(42, 134, .72) + lid(42, 134, .72) + box(158, 134, .72) + lid(158, 134, .72) + ball(100, 148, 17),
};

/* numbers, clocks, days */
const T = (x, y, s, t, f = C.teal, w = 800, x2 = '') => `<text x="${x}" y="${y}" font-size="${s}" font-weight="${w}" fill="${f}" text-anchor="middle" ${x2}>${esc(t)}</text>`;
const num = n => {
  n = +n; let d = '';
  if (n <= 12) { const per = n <= 5 ? n : n <= 10 ? 5 : 6, rows = Math.ceil(n / per); for (let i = 0; i < n; i++) { const r = i / per | 0, k = Math.min(per, n - r * per); d += NQ(100 + (i % per - (k - 1) / 2) * 27, 158 + (r - (rows - 1) / 2) * 27, 23, C.amber); } }
  const s = String(n), z = s.length > 3 ? 62 : s.length > 2 ? 74 : 92;
  return T(100, n <= 12 ? 104 : 118, z, urNum(n), C.teal, 700, 'class="un"') + T(170, 40, 26, s, '#4a636b', 700) + d;
};
const clock = t => {
  const [h, m] = t.split(':').map(Number), p = (a, r) => [100 + r * Math.sin(a * Math.PI / 180), 88 - r * Math.cos(a * Math.PI / 180)].map(v => v.toFixed(1)).join(' ');
  let k = ''; for (let i = 0; i < 12; i++) k += `<path d="M${p(i * 30, i % 3 ? 62 : 58)}L${p(i * 30, 67)}" stroke="${C.ink}" stroke-width="${i % 3 ? 3 : 6}" stroke-linecap="round"/>`;
  return `<circle cx="100" cy="88" r="76" fill="#fff" stroke="${C.teal}" stroke-width="7"/>${k}<path d="M100 88L${p((h % 12) * 30 + m / 2, 38)}" stroke="${C.ink}" stroke-width="9" stroke-linecap="round"/><path d="M100 88L${p(m * 6, 56)}" stroke="${C.rose}" stroke-width="6" stroke-linecap="round"/><circle cx="100" cy="88" r="6" fill="${C.ink}"/>${T(100, 194, 32, t)}`;
};
const DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
const cal = n => { n = +n;
  return `<rect x="22" y="26" width="156" height="150" rx="14" fill="#fff" stroke="${C.teal}" stroke-width="6"/><path d="M22 62V40a14 14 0 0 1 14-14H164a14 14 0 0 1 14 14V62z" fill="${C.teal}"/><path d="M62 16V38M138 16V38" stroke="${C.amber}" stroke-width="8" stroke-linecap="round"/>
  ${n ? T(100, 122, 50, DAYS[n - 1]) : T(100, 122, 54, '7')}${DAYS.map((d, i) => NQ(43 + i * 19, 152, i === n - 1 ? 21 : 14, !n || i === n - 1 ? C.amber : C.line)).join('')}`; };
const day = n => { n = +n; let o = `<path d="M16 146H176m-9-9 10 9-10 9" fill="none" stroke="${C.line}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`;
  for (let i = -2; i <= 2; i++) { const x = 100 + i * 36, h = i === n || (n === 2 && i === -2); o += `<rect x="${x - (h ? 20 : 14)}" y="${h ? 72 : 82}" width="${h ? 40 : 28}" height="${h ? 50 : 34}" rx="6" fill="${h ? C.amber : '#fff'}" stroke="${C.teal}" stroke-width="4"/><path d="M${x - (h ? 20 : 14)} ${h ? 84 : 91}h${h ? 40 : 28}" stroke="${C.teal}" stroke-width="4"/>`; if (!i) o += `<circle cx="100" cy="42" r="14" fill="${C.amber}"/>` + [0, 45, 90, 135, 180, 225, 270, 315].map(a => `<path transform="rotate(${a} 100 42)" d="M100 22V16" stroke="${C.amber}" stroke-width="5" stroke-linecap="round"/>`).join(''); }
  return o; };
const tag = t => `<g transform="rotate(-14 100 100)"><path d="M30 100 62 58H172a10 10 0 0 1 10 10v64a10 10 0 0 1-10 10H62z" fill="${C.gold}" stroke="${C.brown}" stroke-width="6" stroke-linejoin="round"/><circle cx="60" cy="100" r="8" fill="#fff" stroke="${C.brown}" stroke-width="5"/>${T(124, 117, t.length > 3 ? 42 : 54, t, C.brown)}</g>`;
const QE = { where: '1f4cd', when: '1f552', why: '1f4a1', who: '1f464', whom: '1f449', how: '1f6e0', howmuch: '1f522' };

/* when it happens: the three dots stand for past, now and future */
const TIME = { past: [1, 0, 0], now: [0, 1, 0], fut: [0, 0, 1], habit: [1, 1, 1] };
const time = m => `<svg class="tm" viewBox="0 0 96 34" aria-hidden="true"><rect x="1" y="1" width="94" height="32" rx="16" fill="#fff" stroke="${C.teal}" stroke-width="2"/><path d="M14 17H82" stroke="${C.line}" stroke-width="3"/>${TIME[m].map((on, i) => NQ(21 + i * 27, 17, on ? 24 : 13, on ? C.teal : '#fff', `stroke="${C.teal}" stroke-width="${on ? 0 : 26}"`)).join('')}</svg>`;

let lazy = false, src = (dir, name) => `${dir}/${name}.webp`;
const EMO = () => window.COURSE?.emo || {};
const img = (dir, n, c = '') => `<img class="${c}" src="${src(dir, n)}" alt="" draggable="false" decoding="async"${lazy ? ' loading="lazy"' : ''}>`;
const HUES = ['#e7e1f8', '#e4f2da', '#fdebc6', '#dae9fb', '#fce6ea', '#dcf0ef'];
const hue = s => HUES[[...s].reduce((a, c) => a + c.codePointAt(0), 0) % 6];
function one(x) {
  const m = /^(num|clk|cal|day|pos|pro|q|tag|txt):(.+)$/.exec(x);
  if (m) {
    const [, k, v] = m;
    if (k === 'num') return svg(num(v)); if (k === 'clk') return svg(clock(v)); if (k === 'cal') return svg(cal(v)); if (k === 'day') return svg(day(v));
    if (k === 'tag') return svg(tag(v)); if (k === 'pos') return svg(POS[v]()); if (k === 'pro') return svg(PRO[v]());
    if (k === 'q') return `<span class="em" style="background:${hue(v + 'q')}"><span class="qm" lang="ur">؟</span>${img('pics', 'e-' + QE[v], 'qe')}</span>`;
    return `<span class="em tx" style="background:#0c5a61"><span class="ur" lang="ur">${esc(v)}</span></span>`;
  }
  if (/[a-z]/i.test(x)) return img('pics', x, 'ph');
  return `<span class="em" style="background:${hue(x)}">${img('pics', 'e-' + EMO()[x], 'eo')}</span>`;
}
function part(x) {
  let no = false, ask = false, how = '', n = 1, m;
  while ((m = /^([!?])/.exec(x))) { if (m[1] === '!') no = true; else ask = true; x = x.slice(1); }
  if ((m = /^(near|far):/.exec(x))) { how = m[1]; x = x.slice(m[0].length); }
  if ((m = /\*(\d)$/.exec(x))) { n = +m[1]; x = x.slice(0, -2); }
  const o = one(x), body = n > 1 ? `<span class="many m${n}">${`<span>${o}</span>`.repeat(n)}</span>` : o;
  const hand = how ? img('pics', 'e-1f447', 'hand') : '';
  return `<span class="pt1 ${no ? 'no' : ''} ${how}">${how ? `<span class="wh">${body}</span>${hand}` : body}${no ? '<svg class="x" viewBox="0 0 100 100" aria-hidden="true"><path d="M12 12 88 88M88 12 12 88"/></svg>' : ''}${ask ? '<span class="ask" lang="ur" aria-hidden="true">؟</span>' : ''}</span>`;
}
function draw(p, label = '') {
  const m = /^(.*?)(?:@(\w+))?$/.exec(p), mod = m[2]; let b = m[1], cmp = b.includes('>') ? 'cmp gt' : b.includes('<') ? 'cmp lt' : '';
  let whole = ''; if (b[0] === '?' && /[+<>]/.test(b)) { whole = '<span class="ask" lang="ur" aria-hidden="true">؟</span>'; b = b.slice(1); }
  const ps = b.split(/[+<>]/);
  return `<span class="pic n${ps.length} ${cmp}" ${label ? `role="img" aria-label="${esc(label)}"` : 'aria-hidden="true"'}>${ps.map(part).join('')}${whole}${TIME[mod] ? time(mod) : mod ? `<span class="wb">${svg(PRO[mod]())}</span>` : ''}</span>`;
}
// the picture files a code needs
function files(p) {
  const o = []; const b = p.replace(/@\w+$/, '');
  for (let x of b.split(/[+<>]/)) {
    x = x.replace(/^[!?]+/, ''); if (/^(near|far):/.test(x)) { o.push('e-1f447'); x = x.replace(/^(near|far):/, ''); }
    x = x.replace(/\*\d$/, ''); const q = /^q:(.+)/.exec(x);
    if (q) o.push('e-' + QE[q[1]]); else if (/^(num|clk|cal|day|pos|pro|tag|txt):/.test(x)) continue; else o.push(/[a-z]/i.test(x) ? x : 'e-' + EMO()[x]);
  }
  return o;
}
return { draw, files, time, svg, NQ, C, setSrc: f => { src = f; }, setLazy: v => { lazy = v; } };
})();
