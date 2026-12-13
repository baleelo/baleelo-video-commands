// Shared drawing code for the Baleelo animation pages (scripts/animate.py inlines it). MIT licence.
// Colours: neon #E0F353 only on ink, never on white; no orange. Theme "dark" (default) = ink background,
// theme "light" = white background with ink accents.
const [W, H] = String(SPEC.size || '1080x1920').split('x').map(Number);
const U = Math.min(W / 1080, H / 1350);                 // scale unit
const PORTRAIT = H > W * 1.2;
const DARK = (SPEC.theme || 'dark') !== 'light';
const C = DARK
  ? {bg: '#141413', ink: '#FFFFFF', soft: '#C9C8C2', muted: '#8A8984', line: 'rgba(255,255,255,0.14)', accent: '#E0F353', accentInk: '#141413', fill: '#3A3A37', fill2: '#5E5D59'}
  : {bg: '#FFFFFF', ink: '#141413', soft: '#3A3A37', muted: '#8A8984', line: 'rgba(20,20,19,0.12)', accent: '#141413', accentInk: '#FFFFFF', fill: '#E4E3DE', fill2: '#C9C8C2'};
const FONT = '"Segoe UI", Inter, -apple-system, "SF Pro Display", Helvetica, Arial, sans-serif';
const cv = document.getElementById('c'); cv.width = W; cv.height = H;
const g = cv.getContext('2d');
// Text and graphics stay inside the Instagram 4:5 grid crop on a 9:16 video (y 285 to 1635 of 1920).
const TOP = PORTRAIT ? 330 * H / 1920 : 70 * U, BOTTOM = PORTRAIT ? 1590 * H / 1920 : H - 60 * U;

const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, t) => a + (b - a) * t;
const ease = t => { t = clamp(t); return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
const easeOut = t => 1 - Math.pow(1 - clamp(t), 3);
const backOut = t => { t = clamp(t); const c = 1.6; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
const seg = (t, a, b) => clamp((t - a) / (b - a));       // 0..1 progress of t between a and b

function fmtNum(v, dec) {
  const a = Math.abs(v), d = dec != null ? dec : 0;
  if (a >= 1e9) return (v / 1e9).toFixed(a >= 1e10 ? 0 : 1).replace(/\.0$/, '') + 'B';
  if (a >= 1e6) return (v / 1e6).toFixed(a >= 1e7 ? 0 : 1).replace(/\.0$/, '') + 'M';
  if (a >= 1e4) return (v / 1e3).toFixed(a >= 1e5 ? 0 : 1).replace(/\.0$/, '') + 'K';
  return v.toLocaleString('en-AU', {maximumFractionDigits: d, minimumFractionDigits: d});
}

function wrapLines(text, size, weight, maxW) {
  g.font = `${weight} ${size}px ${FONT}`; const words = String(text || '').split(/\s+/).filter(Boolean); const out = []; let cur = '';
  for (const w of words) { const t = cur ? cur + ' ' + w : w; if (g.measureText(t).width <= maxW || !cur) cur = t; else { out.push(cur); cur = w; } }
  if (cur) out.push(cur); return out;
}

// Title block at the top: fades and rises in. Returns the y below it.
function drawTitle(t, title, subtitle) {
  const k = easeOut(seg(t, 0.05, 0.6)); let size = (PORTRAIT ? 76 : 60) * U, lines;
  while (true) { lines = wrapLines(title, size, 700, W - 140 * U); if (lines.length <= 2 || size < 44 * U) break; size -= 4 * U; }
  g.save(); g.globalAlpha = k; g.fillStyle = C.ink; g.textAlign = 'center'; g.textBaseline = 'top'; g.font = `700 ${size}px ${FONT}`;
  let y = TOP + (1 - k) * 24 * U;
  for (const l of lines) { g.fillText(l, W / 2, y); y += size * 1.12; }
  if (subtitle) { g.font = `400 ${34 * U}px ${FONT}`; g.fillStyle = C.soft; g.fillText(subtitle, W / 2, y + 10 * U); y += 56 * U; }
  g.restore(); return y + 30 * U;
}

function drawSource(t, text) {
  if (!text) return; g.save(); g.globalAlpha = easeOut(seg(t, 0.8, 1.4)); g.fillStyle = C.muted; g.textAlign = 'center'; g.textBaseline = 'bottom';
  g.font = `400 ${26 * U}px ${FONT}`; g.fillText('Source: ' + text, W / 2, BOTTOM); g.restore();
}

function clear() { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.fillStyle = C.bg; g.fillRect(0, 0, W, H); }

function pill(x, y, w, h, r) { g.beginPath(); g.roundRect(x, y, w, h, r); }

// A simple stick figure (no faces of real people, no children). pose: {walk 0..1 phase, arm 0..1, phone bool, scale}
function stickFigure(x, y, s, ph, opts = {}) {
  g.save(); g.translate(x, y); g.scale(s, s); g.strokeStyle = opts.color || C.ink; g.fillStyle = opts.color || C.ink;
  g.lineWidth = 7; g.lineCap = 'round'; g.lineJoin = 'round';
  const sw = Math.sin(ph * Math.PI * 2) * (opts.stride != null ? opts.stride : 0.5), bob = Math.abs(Math.sin(ph * Math.PI * 2)) * (opts.bob || 0);
  const hip = [0, -95 - bob], neck = [0, -175 - bob];
  g.beginPath(); g.moveTo(...hip); g.lineTo(sw * 30, -48 - bob / 2); g.lineTo(sw * 40, 0); g.moveTo(...hip); g.lineTo(-sw * 30, -48 - bob / 2); g.lineTo(-sw * 40, 0); g.stroke();
  g.beginPath(); g.moveTo(...hip); g.lineTo(...neck); g.stroke();
  const arm = opts.arm != null ? opts.arm : sw;
  if (opts.phone) { g.beginPath(); g.moveTo(0, -160 - bob); g.lineTo(30, -125 - bob); g.lineTo(42, -150 - bob); g.stroke();
    g.save(); g.fillStyle = opts.accent || C.accent; g.translate(44, -165 - bob); g.rotate(-0.25); pill(-12, -22, 24, 40, 5); g.fill(); g.restore();
    g.beginPath(); g.moveTo(0, -160 - bob); g.lineTo(-28 - arm * 10, -110 - bob); g.lineTo(-30, -78 - bob); g.stroke(); }
  else { g.beginPath(); g.moveTo(0, -160 - bob); g.lineTo(-arm * 34, -112 - bob); g.lineTo(-arm * 44, -70 - bob); g.moveTo(0, -160 - bob); g.lineTo(arm * 34, -112 - bob); g.lineTo(arm * 44, -70 - bob); g.stroke(); }
  g.beginPath(); g.arc(0, -205 - bob, 30, 0, Math.PI * 2); g.fillStyle = opts.head || (DARK ? C.bg : '#FFFFFF'); g.fill(); g.stroke();
  if (opts.mood === 'tired') { g.beginPath(); g.moveTo(-14, -210 - bob); g.lineTo(-4, -210 - bob); g.moveTo(4, -210 - bob); g.lineTo(14, -210 - bob); g.moveTo(-10, -190 - bob); g.lineTo(10, -192 - bob); g.lineWidth = 4; g.stroke(); }
  else { g.beginPath(); g.arc(-10, -210 - bob, 3.5, 0, 7); g.arc(10, -210 - bob, 3.5, 0, 7); g.fill(); g.beginPath(); g.lineWidth = 4; g.arc(0, -198 - bob, 11, 0.15 * Math.PI, 0.85 * Math.PI); g.stroke(); }
  g.restore();
}
