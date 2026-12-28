// محرك «رسمتك فيكتور» — كل الشغل بجهاز المستخدم، بدون أي مكتبة.
// trace({data,width,height}, opts) → {w,h,layers:[{color,d,nodes}],nodes}
let KEEP = null; // آخر أشكال طلعناها: تغيير عدد النقاط يعيد الرسم منها بدون ما يعيد كل الشغل
function trace(img, o, tick = () => {}) {
  if (!img) img = KEEP.img;
  const W = img.width, H = img.height, N = W * H; let px = img.data;
  const clamp = (v, a, b) => v < a ? a : v > b ? b : v;

  // ---------- أدوات الصورة ----------
  function blur(src, s) { // gaussian ≈ 3 مرات box
    if (s < 0.3) return src;
    let a = src, b = new Float32Array(N);
    const r = Math.max(1, Math.round(s * 0.95)), k = 1 / (2 * r + 1);
    for (let p = 0; p < 3; p++) {
      for (let y = 0; y < H; y++) { let i = y * W, sum = a[i] * (r + 1); for (let x = 0; x < r; x++) sum += a[i + Math.min(x, W - 1)];
        for (let x = 0; x < W; x++) { sum += a[i + Math.min(x + r, W - 1)] - (x ? a[i + Math.max(x - r - 1, 0)] : a[i]); b[i + x] = sum * k; } }
      const c = p ? a : new Float32Array(N);
      for (let x = 0; x < W; x++) { let sum = b[x] * (r + 1); for (let y = 0; y < r; y++) sum += b[Math.min(y, H - 1) * W + x];
        for (let y = 0; y < H; y++) { sum += b[Math.min(y + r, H - 1) * W + x] - (y ? b[Math.max(y - r - 1, 0) * W + x] : b[x]); c[y * W + x] = sum * k; } }
      a = c; if (p < 2) b = new Float32Array(N);
    }
    return a;
  }
  const lightBlur = (src, s) => { // نواة صغيرة دقيقة للتنعيم الخفيف
    const r = Math.ceil(s * 2.5), g = []; let t = 0; for (let i = -r; i <= r; i++) { g.push(Math.exp(-i * i / (2 * s * s))); t += g[i + r]; }
    const b = new Float32Array(N), c = new Float32Array(N);
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { let v = 0; for (let i = -r; i <= r; i++) v += g[i + r] * src[y * W + clamp(x + i, 0, W - 1)]; b[y * W + x] = v / t; }
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { let v = 0; for (let i = -r; i <= r; i++) v += g[i + r] * b[clamp(y + i, 0, H - 1) * W + x]; c[y * W + x] = v / t; }
    return c;
  };

  // ---------- الحواف: marching squares بدقة أصغر من البكسل ----------
  // f > 0 داخل الشكل. يرجع حلقات نقاط [x0,y0,x1,y1…]
  function contours(f) {
    const w = W + 2, h = H + 2, at = (x, y) => (x < 1 || y < 1 || x > W || y > H) ? -1e-3 : f[(y - 1) * W + x - 1];
    const next = new Map(); // حافة → حافة (الشكل دايماً على اليسار)
    const hE = (x, y) => (y * w + x) * 2, vE = (x, y) => (y * w + x) * 2 + 1;
    for (let y = 0; y < h - 1; y++) for (let x = 0; x < w - 1; x++) {
      const a = at(x, y), b = at(x + 1, y), c = at(x + 1, y + 1), d = at(x, y + 1);
      const k = (a > 0) | (b > 0) << 1 | (c > 0) << 2 | (d > 0) << 3;
      if (!k || k === 15) continue;
      const T = hE(x, y), R = vE(x + 1, y), B = hE(x, y + 1), L = vE(x, y), mid = (a + b + c + d) > 0;
      switch (k) {
        case 1: next.set(L, T); break; case 2: next.set(T, R); break; case 3: next.set(L, R); break; case 4: next.set(R, B); break;
        case 5: if (mid) { next.set(L, B); next.set(R, T); } else { next.set(L, T); next.set(R, B); } break;
        case 6: next.set(T, B); break; case 7: next.set(L, B); break; case 8: next.set(B, L); break; case 9: next.set(B, T); break;
        case 10: if (mid) { next.set(T, L); next.set(B, R); } else { next.set(T, R); next.set(B, L); } break;
        case 11: next.set(B, R); break; case 12: next.set(R, L); break; case 13: next.set(R, T); break; case 14: next.set(T, L); break;
      }
    }
    const loops = [];
    while (next.size) {
      const s = next.keys().next().value; let e = s; const P = [];
      do {
        const n = next.get(e); if (n === undefined) break; next.delete(e);
        const q = e >> 1, x = q % w, y = (q / w) | 0, a = at(x, y), b = (e & 1) ? at(x, y + 1) : at(x + 1, y), t = clamp(a / (a - b), 0.02, 0.98);
        P.push((e & 1 ? x : x + t) - 0.5, (e & 1 ? y + t : y) - 0.5); e = n; // مركز البكسل +0.5 ناقص الحد الزايد
      } while (e !== s);
      if (P.length >= 8) loops.push(P);
    }
    return loops;
  }
  const area = P => { let s = 0; for (let i = 0, n = P.length; i < n; i += 2) { const j = (i + 2) % n; s += P[i] * P[j + 1] - P[j] * P[i + 1]; } return s / 2; };

  // ---------- من نقاط إلى منحنيات بيزيير (Schneider) ----------
  function resample(P, step) { // نقاط متساوية البعد
    const n = P.length / 2; let L = 0; const seg = [];
    for (let i = 0; i < n; i++) { const j = (i + 1) % n, l = Math.hypot(P[2 * j] - P[2 * i], P[2 * j + 1] - P[2 * i + 1]); seg.push(l); L += l; }
    const m = Math.max(8, Math.round(L / step)), d = L / m, Q = []; let i = 0, acc = 0;
    for (let k = 0; k < m; k++) { const t = k * d; while (i < n - 1 && acc + seg[i] < t) acc += seg[i++]; const u = seg[i] ? (t - acc) / seg[i] : 0, j = (i + 1) % n;
      Q.push([P[2 * i] + (P[2 * j] - P[2 * i]) * u, P[2 * i + 1] + (P[2 * j + 1] - P[2 * i + 1]) * u]); }
    return Q;
  }
  function corners(Q, reach, deg) {
    const n = Q.length, ang = new Float32Array(n), out = [];
    if (n < reach * 3) return out;
    for (let i = 0; i < n; i++) { const a = Q[(i - reach + n) % n], b = Q[i], c = Q[(i + reach) % n];
      const u = Math.atan2(b[1] - a[1], b[0] - a[0]), v = Math.atan2(c[1] - b[1], c[0] - b[0]); let t = Math.abs(v - u); if (t > Math.PI) t = 2 * Math.PI - t; ang[i] = t; }
    const min = deg * Math.PI / 180;
    for (let i = 0; i < n; i++) { if (ang[i] < min) continue; let top = true; for (let k = 1; k <= reach; k++) { if (ang[(i + k) % n] > ang[i] || ang[(i - k + n) % n] >= ang[i]) { top = false; break; } } if (top) out.push(i); }
    return out;
  }
  function soften(Q, C, s) { // تنعيم على طول الخط، والزوايا ثابتة
    if (s <= 0) return Q; const n = Q.length, r = Math.ceil(s * 2), fix = new Uint8Array(n), dist = new Int32Array(n).fill(1e6);
    for (const c of C) for (let k = -r; k <= r; k++) { const i = (c + k + n) % n; dist[i] = Math.min(dist[i], Math.abs(k)); }
    return Q.map((p, i) => { const R = Math.min(r, dist[i], (n >> 1) - 1); if (R < 1) return p; let x = 0, y = 0, t = 0;
      for (let k = -R; k <= R; k++) { const g = Math.exp(-k * k / (2 * s * s)), q = Q[(i + k + n) % n]; x += g * q[0]; y += g * q[1]; t += g; } return [x / t, y / t]; });
  }
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1]], dot = (a, b) => a[0] * b[0] + a[1] * b[1], unit = v => { const l = Math.hypot(v[0], v[1]) || 1; return [v[0] / l, v[1] / l]; };
  const bez = (b, t) => { const m = 1 - t, a0 = m * m * m, a1 = 3 * m * m * t, a2 = 3 * m * t * t, a3 = t * t * t; return [a0 * b[0][0] + a1 * b[1][0] + a2 * b[2][0] + a3 * b[3][0], a0 * b[0][1] + a1 * b[1][1] + a2 * b[2][1] + a3 * b[3][1]]; };
  function fit(p, t1, t2, tol, out, depth) {
    const n = p.length;
    if (n === 2) { const d = Math.hypot(p[1][0] - p[0][0], p[1][1] - p[0][1]) / 3; out.push([p[0], [p[0][0] + t1[0] * d, p[0][1] + t1[1] * d], [p[1][0] + t2[0] * d, p[1][1] + t2[1] * d], p[1]]); return; }
    let u = [0]; for (let i = 1; i < n; i++) u.push(u[i - 1] + Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1])); const L = u[n - 1] || 1; u = u.map(v => v / L);
    let b, worst, at;
    for (let it = 0; it < 5; it++) {
      let c00 = 0, c01 = 0, c11 = 0, x0 = 0, x1 = 0; const P0 = p[0], P3 = p[n - 1];
      for (let i = 0; i < n; i++) { const t = u[i], m = 1 - t, b1 = 3 * m * m * t, b2 = 3 * m * t * t, b0 = m * m * m, b3 = t * t * t, A1 = [t1[0] * b1, t1[1] * b1], A2 = [t2[0] * b2, t2[1] * b2];
        c00 += dot(A1, A1); c01 += dot(A1, A2); c11 += dot(A2, A2); const r = [p[i][0] - P0[0] * (b0 + b1) - P3[0] * (b2 + b3), p[i][1] - P0[1] * (b0 + b1) - P3[1] * (b2 + b3)]; x0 += dot(A1, r); x1 += dot(A2, r); }
      const det = c00 * c11 - c01 * c01, ch = Math.hypot(P3[0] - P0[0], P3[1] - P0[1]); let l = det ? (x0 * c11 - x1 * c01) / det : 0, r = det ? (c00 * x1 - c01 * x0) / det : 0;
      if (l < 1e-3 * ch || r < 1e-3 * ch || l > 3 * L || r > 3 * L) l = r = Math.max(ch, L * 0.6) / 3;
      b = [P0, [P0[0] + t1[0] * l, P0[1] + t1[1] * l], [P3[0] + t2[0] * r, P3[1] + t2[1] * r], P3];
      worst = 0; at = n >> 1; for (let i = 1; i < n - 1; i++) { const q = bez(b, u[i]), e = (q[0] - p[i][0]) ** 2 + (q[1] - p[i][1]) ** 2; if (e > worst) { worst = e; at = i; } }
      if (worst < tol * tol) { out.push(b); return; }
      if (worst > tol * tol * 30) break;
      u = u.map((t, i) => { const q = bez(b, t), m = 1 - t, d1 = [0, 1].map(k => 3 * (m * m * (b[1][k] - b[0][k]) + 2 * m * t * (b[2][k] - b[1][k]) + t * t * (b[3][k] - b[2][k]))), d2 = [0, 1].map(k => 6 * (m * (b[2][k] - 2 * b[1][k] + b[0][k]) + t * (b[3][k] - 2 * b[2][k] + b[1][k])));
        const e = sub(q, p[i]), den = dot(d1, d1) + dot(e, d2); return den ? clamp(t - dot(e, d1) / den, 0, 1) : t; });
    }
    if (depth > 40) { out.push(b); return; }
    at = clamp(at, 1, n - 2); const k = Math.min(3, at, n - 1 - at), c = unit(sub(p[at - k], p[at + k]));
    fit(p.slice(0, at + 1), t1, c, tol, out, depth + 1); fit(p.slice(at), [-c[0], -c[1]], t2, tol, out, depth + 1);
  }
  const f1 = v => { const s = v.toFixed(1); return s.endsWith('.0') ? s.slice(0, -2) : s; };
  function toPath(P, smooth, tol) {
    let Q = resample(P, 1.5); const per = Q.length * 1.5;
    const reach = clamp(Math.round(per / 90), 3, 6), C = corners(Q, reach, 46 + smooth * 16); Q = soften(Q, C, 0.8 + smooth * 3.2);
    const n = Q.length, cuts = C.length ? C : [0]; let d = '', nodes = 0;
    for (let i = 0; i < cuts.length; i++) {
      const a = cuts[i], z = i + 1 < cuts.length ? cuts[i + 1] : cuts[0] + n, seg = []; for (let k = a; k <= z; k++) seg.push(Q[k % n]);
      let t1, t2; const m = Math.min(3, seg.length - 1);
      if (C.length) { t1 = unit(sub(seg[m], seg[0])); t2 = unit(sub(seg[seg.length - 1 - m], seg[seg.length - 1])); }
      else { t1 = unit(sub(Q[3 % n], Q[(n - 3) % n])); t2 = [-t1[0], -t1[1]]; }
      const B = [], s0 = seg[0], s1 = seg[seg.length - 1], len = Math.hypot(s1[0] - s0[0], s1[1] - s0[1]) || 1;
      // ضلع بين زاويتين وشبه مستقيم؟ خله خط مستقيم
      let bow = 0; if (cuts.length > 1) for (const q of seg) bow = Math.max(bow, Math.abs((s1[0] - s0[0]) * (q[1] - s0[1]) - (s1[1] - s0[1]) * (q[0] - s0[0])) / len);
      if (cuts.length > 1 && len > 6 && bow < Math.min(tol * 1.5, len * .035)) B.push([s0, s0, s1, s1]); else fit(seg, t1, t2, tol, B, 0); if (!i) d += `M${f1(seg[0][0])} ${f1(seg[0][1])}`;
      for (const b of B) { const ch = Math.hypot(b[3][0] - b[0][0], b[3][1] - b[0][1]) || 1, off = q => Math.abs((b[3][0] - b[0][0]) * (q[1] - b[0][1]) - (b[3][1] - b[0][1]) * (q[0] - b[0][0])) / ch;
        d += off(b[1]) < 0.35 && off(b[2]) < 0.35 ? `L${f1(b[3][0])} ${f1(b[3][1])}` : `C${f1(b[1][0])} ${f1(b[1][1])} ${f1(b[2][0])} ${f1(b[2][1])} ${f1(b[3][0])} ${f1(b[3][1])}`; nodes++; }
    }
    return { d: d + 'Z', nodes };
  }
  let specks = 0;
  function shape(f, color) {
    let L = contours(f).map(P => [area(P), P]).filter(l => Math.abs(l[0]) > 1.5), top = 0; for (const [A] of L) if (Math.abs(A) > Math.abs(top)) top = A;
    // البقعة أصغر من سماكة القلم. نقطة الحرف قد القلم أو أكبر، فما تنشال
    let net = 0, per = 0; for (const [A, P] of L) if (Math.abs(A) > Math.abs(top) * .04) { net += A * Math.sign(top); for (let i = 0, n = P.length; i < n; i += 2) { const j = (i + 2) % n; per += Math.hypot(P[i] - P[j], P[i + 1] - P[j + 1]); } }
    const pen = per ? 2 * net / per : 0, spot = !o.clean ? 6 : Math.max(8, o.colors > 1 ? N * .00005 : Math.min(N * .00012, (pen * .62) ** 2 * .785));
    L = L.filter(([A]) => { const ok = Math.abs(A) >= (A * top > 0 ? spot : Math.max(6, spot / 3)); if (!ok) specks++; return ok; }).map(([A, P]) => [Math.abs(A), P]);
    if (L.length > 3000) { L.sort((a, b) => b[0] - a[0]); specks += L.length - 3000; L = L.slice(0, 3000); } // صورة مو رسمة: ما نخلي الجهاز يعلّق
    return L.length ? { color, loops: L.map(x => x[1]) } : null;
  }
  // أي شي أسود لازق بطرف الصورة (طاولة، ظل، صبع) ينشال كامل، مع اللي داخله
  function dropEdges(f) {
    const st = [], hit = i => { if (f[i] > 0) { f[i] = -1e-3; st.push(i); } };
    for (let x = 0; x < W; x++) { hit(x); hit((H - 1) * W + x); } for (let y = 0; y < H; y++) { hit(y * W); hit(y * W + W - 1); }
    while (st.length) { const i = st.pop(), x = i % W; if (x) hit(i - 1); if (x < W - 1) hit(i + 1); if (i >= W) hit(i - W); if (i < N - W) hit(i + W); }
  }
  // detail: 0 أقل نقاط ممكنة، 1 أدق شي
  const tolOf = d => 0.2 * Math.pow(24, 1 - d);
  const build = (shapes, d) => shapes.map(s => { if (s.d) return s; let p = '', nodes = 0; for (const P of s.loops) { const r = toPath(P, o.smooth, tolOf(d)); p += r.d; nodes += r.nodes; } return { color: s.color, d: p, nodes, count: s.loops.length }; });
  const total = L => L.reduce((s, l) => s + l.nodes, 0);

  // ورقة فاتحة على سطح أغمق منها: نلقى الورقة (شكل بأربع زوايا) ونمسح كل اللي براها
  function sheet() {
    const q = Math.max(1, Math.max(W, H) / 240), w = Math.floor(W / q), h = Math.floor(H / q), M = w * h, L = new Float32Array(M), hist = new Float64Array(256);
    if (w < 40 || h < 40) return;
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let s = 0; for (let k = 0; k < 9; k++) { const i = (Math.min(H - 1, ((y + (k / 3 | 0) / 3) * q) | 0) * W + Math.min(W - 1, ((x + k % 3 / 3) * q) | 0)) * 4; s += px[i] * .299 + px[i + 1] * .587 + px[i + 2] * .114; } L[y * w + x] = s / 9; hist[(s / 9) | 0]++; }
    let sum = 0, wB = 0, sB = 0, best = -1, th = 0; for (let i = 0; i < 256; i++) sum += i * hist[i];
    for (let i = 0; i < 256; i++) { wB += hist[i]; const wF = M - wB; if (!wB || !wF) continue; sB += i * hist[i]; const m = sB / wB - (sum - sB) / wF; if (wB * wF * m * m > best) { best = wB * wF * m * m; th = i; } }
    let out = 0, per = 0; for (let x = 0; x < w; x++) { out += (L[x] <= th) + (L[M - 1 - x] <= th); per += 2; } for (let y = 0; y < h; y++) { out += (L[y * w] <= th) + (L[y * w + w - 1] <= th); per += 2; }
    if (out < per * .6) return; // الحدود فاتحة: الورقة مالية الصورة
    const seen = new Uint8Array(M); let big = [];
    for (let s = 0; s < M; s++) if (!seen[s] && L[s] > th) { const st = [s], c = []; seen[s] = 1; while (st.length) { const i = st.pop(), x = i % w; c.push(i); for (const j of [x ? i - 1 : -1, x < w - 1 ? i + 1 : -1, i - w, i + w]) if (j >= 0 && j < M && !seen[j] && L[j] > th) { seen[j] = 1; st.push(j); } } if (c.length > big.length) big = c; }
    if (big.length < M * .12) return;
    const P = big.map(i => [i % w, (i / w) | 0]).sort((a, b) => a[0] - b[0] || a[1] - b[1]), X = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
    const half = P => { const r = []; for (const p of P) { while (r.length > 1 && X(r[r.length - 2], r[r.length - 1], p) <= 0) r.pop(); r.push(p); } r.pop(); return r; };
    const Hl = [...half(P), ...half(P.slice().reverse())], n = Hl.length; if (n < 4) return;
    let hull = 0; for (let i = 1; i < n - 1; i++) hull += X(Hl[0], Hl[i], Hl[i + 1]) / 2;
    // أكبر شكل رباعي داخل الغلاف: الورقة تعبيه، والدايرة لا
    let quad = 0; for (let a = 0; a < n; a++) for (let c = a + 2; c < n; c++) { let u = 0, v = 0, b = -1, d = -1; for (let k = 0; k < n; k++) { const t = X(Hl[a], Hl[c], Hl[k]) / 2; if (t < u) { u = t; b = k; } if (t > v) { v = t; d = k; } } if (v - u > quad && b >= 0 && d >= 0) { quad = v - u; } }
    // زوايا الورقة برا الكادر؟ عادي، بس لازم تكون مساحتها معبّية
    let cut = 0; for (const i of big) { const x = i % w, y = i / w | 0; if (!x || !y || x === w - 1 || y === h - 1) cut++; }
    if (big.length < hull * .45 || !(quad > hull * .9 || (cut > per * .03 && big.length > hull * .6))) return;
    const col = [0, 1, 2].map(c => { const s = []; for (let k = 0; k < big.length; k += Math.max(1, big.length / 500 | 0)) { const i = big[k]; s.push(px[((Math.min(H - 1, ((i / w | 0) + .5) * q | 0)) * W + Math.min(W - 1, (i % w + .5) * q | 0)) * 4 + c]); } s.sort((a, b) => a - b); return s[s.length >> 1]; });
    const pad = 2.2, E = Hl.map((p, i) => { const r = Hl[(i + 1) % n], l = Math.hypot(r[0] - p[0], r[1] - p[1]) || 1; return [p, r, l]; }), t = new Uint8ClampedArray(px);
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const p = [x / q - .5, y / q - .5]; for (const [a, b, l] of E) if (X(a, b, p) / l < pad) { const i = (y * W + x) * 4; t[i] = col[0]; t[i + 1] = col[1]; t[i + 2] = col[2]; break; } }
    px = t;
  }

  // ---------- لون واحد: حبر على ورقة ----------
  function ink() {
    tick('أقرا الضوء والظل', .2);
    // PNG شفاف: نحطه على خلفية عكس لونه (شعار أبيض على أسود، والباقي على أبيض)
    let holes = 0, op = 0, sumL = 0; for (let i = 0; i < N; i++) { const a = px[i * 4 + 3]; if (a < 250) holes++; if (a > 128) { op++; sumL += px[i * 4] * .299 + px[i * 4 + 1] * .587 + px[i * 4 + 2] * .114; } }
    if (holes > N * .005) { const bg = op && sumL / op > 190 ? 0 : 255, q = new Uint8ClampedArray(N * 4); for (let i = 0; i < N; i++) { const a = px[i * 4 + 3] / 255; for (let c = 0; c < 3; c++) q[i * 4 + c] = px[i * 4 + c] * a + bg * (1 - a); q[i * 4 + 3] = 255; } px = q; }
    sheet();
    // لون الحدود يقول لنا إذا الخلفية غامقة
    const edge = []; const st = Math.max(1, (W + H) >> 8);
    for (let x = 0; x < W; x += st) edge.push(x, (H - 1) * W + x); for (let y = 0; y < H; y += st) edge.push(y * W, y * W + W - 1);
    const lum = i => (px[i * 4] * .299 + px[i * 4 + 1] * .587 + px[i * 4 + 2] * .114) / 255;
    const all = []; for (let i = 0; i < N; i += Math.max(1, (N / 9000) | 0)) all.push(lum(i)); all.sort((a, b) => a - b);
    const el = edge.map(lum).sort((a, b) => a - b), dark = el[el.length >> 1] < 0.4 && all[all.length >> 1] < 0.4; // ورقة بيضا على طاولة غامقة مو «خلفية غامقة»
    const v = new Float32Array(N); // أقل قناة: عشان القلم الأزرق والأحمر يبين
    for (let i = 0; i < N; i++) { const r = px[i * 4], g = px[i * 4 + 1], b = px[i * 4 + 2]; v[i] = dark ? 1 - Math.max(r, g, b) / 255 : (Math.min(r, g, b) * .6 + (r + g + b) / 3 * .4) / 255; }
    // إضاءة الورقة: أفتح قيمة بكل مربع، ونسكّر فوق الخطوط
    const S = Math.max(4, Math.round(Math.max(W, H) / 160)), bw = Math.ceil(W / S), bh = Math.ceil(H / S); let g = new Float32Array(bw * bh);
    for (let y = 0; y < bh; y++) for (let x = 0; x < bw; x++) { const a = []; for (let j = y * S; j < Math.min(H, y * S + S); j += 2) for (let i = x * S; i < Math.min(W, x * S + S); i += 2) a.push(v[j * W + i]); a.sort((p, q) => p - q); g[y * bw + x] = a[(a.length * .8) | 0]; }
    const morph = (s, R, fn) => { const pass = (s, dx, dy) => { const t = new Float32Array(s.length); for (let y = 0; y < bh; y++) for (let x = 0; x < bw; x++) { let m = s[y * bw + x]; for (let k = -R; k <= R; k++) { const i = x + k * dx, j = y + k * dy; if (i >= 0 && j >= 0 && i < bw && j < bh) m = fn(m, s[j * bw + i]); } t[y * bw + x] = m; } return t; }; return pass(pass(s, 1, 0), 0, 1); };
    const R = 14; g = morph(morph(g, R, Math.max), R, Math.min);
    for (let k = 0; k < 6; k++) { const t = g.slice(); for (let y = 0; y < bh; y++) for (let x = 0; x < bw; x++) { let s = 0, c = 0; for (let j = -2; j <= 2; j++) for (let i = -2; i <= 2; i++) { const X = x + i, Y = y + j; if (X >= 0 && Y >= 0 && X < bw && Y < bh) { s += t[Y * bw + X]; c++; } } g[y * bw + x] = s / c; } }
    // مساحة غامقة كبيرة (لوقو معبّى): الإضاءة ما تنزل تحت نص لون الورقة
    const sorted = Float32Array.from(g).sort(), paper = sorted[(sorted.length * .8) | 0]; for (let i = 0; i < g.length; i++) g[i] = Math.max(g[i], paper * .5);
    let f = new Float32Array(N);
    for (let y = 0; y < H; y++) { const fy = clamp(y / S - .5, 0, bh - 1), y0 = fy | 0, y1 = Math.min(bh - 1, y0 + 1), ty = fy - y0; for (let x = 0; x < W; x++) { const fx = clamp(x / S - .5, 0, bw - 1), x0 = fx | 0, x1 = Math.min(bw - 1, x0 + 1), tx = fx - x0;
      const b = (g[y0 * bw + x0] * (1 - tx) + g[y0 * bw + x1] * tx) * (1 - ty) + (g[y1 * bw + x0] * (1 - tx) + g[y1 * bw + x1] * tx) * ty; f[y * W + x] = clamp(1 - v[y * W + x] / Math.max(b, .08), 0, 1); } }
    f = lightBlur(f, 0.7 + o.smooth * 1.1);
    tick('أفصل الحبر عن الورقة', .5);
    // العتبة: Otsu
    const hist = new Float64Array(256); for (let i = 0; i < N; i++) hist[(f[i] * 255) | 0]++;
    let sum = 0; for (let i = 0; i < 256; i++) sum += i * hist[i]; let wB = 0, sB = 0, best = -1, th = 90; for (let i = 0; i < 256; i++) { wB += hist[i]; if (!wB) continue; const wF = N - wB; if (!wF) break; sB += i * hist[i]; const m = sB / wB - (sum - sB) / wF, q = wB * wF * m * m; if (q > best) { best = q; th = i; } }
    // ورقة فاضية؟ إذا الفرق بين «الحبر» والورقة ضعيف، ما في رسمة. ما نخترع خطوط من حبيبات الصورة
    let w0 = 0, s0 = 0, w1 = 0, s1 = 0; for (let i = 0; i < 256; i++) if (i <= th) { w0 += hist[i]; s0 += i * hist[i]; } else { w1 += hist[i]; s1 += i * hist[i]; }
    if (!w1 || (s1 / w1 - s0 / w0) / 255 < .13) return [];
    const t = clamp(th / 255, .1, .7) * (1 - .55 * o.weight); for (let i = 0; i < N; i++) f[i] -= t;
    if (o.edges) dropEdges(f);
    tick('ألقط أطراف الخطوط', .7);
    const s = shape(f, o.color || '#111111'); return s ? [s] : [];
  }

  // ---------- ألوان: أيقونة أو شعار ----------
  function flat() {
    tick('ألقط الألوان', .15);
    let rough = 0, cnt = 0; for (let i = 4; i < N * 4 - 8; i += 44) { rough += Math.abs(px[i] * 2 - px[i - 4] - px[i + 4]); cnt++; }
    if (rough / cnt > 5) { const q = new Uint8ClampedArray(px); for (let c = 0; c < 3; c++) { const s = new Float32Array(N); for (let i = 0; i < N; i++) s[i] = px[i * 4 + c]; const b = lightBlur(s, 2.2); for (let i = 0; i < N; i++) q[i * 4 + c] = b[i]; } px = q; }
    const K = o.colors, pts = [], lab = i => [px[i * 4], px[i * 4 + 1], px[i * 4 + 2]], step = Math.max(1, (N / 12000) | 0);
    for (let i = 0; i < N; i += step) pts.push(px[i * 4 + 3] < 128 ? [255, 255, 255] : lab(i));
    const D = (a, b) => 2 * (a[0] - b[0]) ** 2 + 4 * (a[1] - b[1]) ** 2 + 3 * (a[2] - b[2]) ** 2;
    const C = [pts[0].slice()]; const best = pts.map(p => D(p, C[0]));
    // نبدي بالألوان اللي لها مساحة: أكثر لون متكرر بعيد عن اللي اخترناهم
    while (C.length < K) { const bins = new Map(); pts.forEach((p, i) => { if (best[i] < 1500) return; const k = (p[0] >> 4) << 8 | (p[1] >> 4) << 4 | p[2] >> 4; bins.set(k, (bins.get(k) || 0) + Math.sqrt(best[i])); }); if (!bins.size) break; let k = 0, m = -1; for (const [a, b] of bins) if (b > m) { m = b; k = a; } const c = [(k >> 8) * 16 + 8, ((k >> 4) & 15) * 16 + 8, (k & 15) * 16 + 8]; C.push(c); pts.forEach((p, i) => { best[i] = Math.min(best[i], D(p, c)); }); }
    const near = p => { let b = 0, m = 1e12; for (let k = 0; k < C.length; k++) { const q = D(p, C[k]); if (q < m) { m = q; b = k; } } return b; };
    for (let it = 0; it < 8; it++) { const s = C.map(() => [0, 0, 0, 0]); for (const p of pts) { const k = near(p); if (D(p, C[k]) > 9000) continue; s[k][0] += p[0]; s[k][1] += p[1]; s[k][2] += p[2]; s[k][3]++; } s.forEach((v, k) => { if (v[3]) C[k] = [v[0] / v[3], v[1] / v[3], v[2] / v[3]]; }); }
    let id = new Uint8Array(N); for (let i = 0; i < N; i++) id[i] = px[i * 4 + 3] < 128 ? near([255, 255, 255]) : near(lab(i));
    const vote = times => { for (let p = 0; p < times; p++) { const t = new Uint8Array(N), c = new Uint8Array(C.length); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { c.fill(0); let m = 0, b = id[y * W + x]; for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const q = id[clamp(y + j, 0, H - 1) * W + clamp(x + i, 0, W - 1)]; if (++c[q] > m) { m = c[q]; b = q; } } t[y * W + x] = m > 4 ? b : id[y * W + x]; } id = t; } };
    vote(2);
    // ألوان وهمية: موجودة بس كخيط رفيع بين لونين (نعومة حواف الصورة). نوزعها على الألوان الصجية
    const all = new Float64Array(C.length), core = new Float64Array(C.length); for (let y = 2; y < H - 2; y++) for (let x = 2; x < W - 2; x++) { const i = y * W + x, k = id[i]; all[k]++; if (id[i - 2] === k && id[i + 2] === k && id[i - 2 * W] === k && id[i + 2 * W] === k) core[k]++; }
    let real = C.map((_, k) => core[k] > all[k] * .3 && core[k] > N * .00008);
    if (real.filter(Boolean).length < 2) { const top = Math.max(...all); real = C.map((_, k) => all[k] > top * .02); } // صورة فيها حبيبات: ناخذ الألوان الكبيرة
    if (real.some(Boolean)) { const to = C.map((c, k) => { if (real[k]) return k; return -1; }); for (let i = 0; i < N; i++) if (to[id[i]] < 0) { const c = px[i * 4 + 3] < 128 ? [255, 255, 255] : lab(i); let b = 0, m = 1e12; for (let k = 0; k < C.length; k++) if (real[k]) { const q = D(c, C[k]); if (q < m) { m = q; b = k; } } id[i] = b; } }
    vote(1 + Math.round(o.clean * 2));
    const n = new Float64Array(C.length), e = new Float64Array(C.length); for (let i = 0; i < N; i++) n[id[i]]++; for (let x = 0; x < W; x++) { e[id[x]]++; e[id[(H - 1) * W + x]]++; } for (let y = 0; y < H; y++) { e[id[y * W]]++; e[id[y * W + W - 1]]++; }
    let bg = 0; e.forEach((v, k) => { if (v > e[bg]) bg = k; }); const hex = c => '#' + c.map(v => clamp(Math.round(v), 0, 255).toString(16).padStart(2, '0')).join('');
    const order = C.map((_, k) => k).filter(k => n[k] && (o.keepBg || k !== bg)).sort((a, b) => n[b] - n[a]), L = [];
    // كل لون ينرسم ومعاه اللي فوقه، عشان ما تطلع فراغات بين الألوان
    order.forEach((k, i) => { tick('أرسم كل لون بروحه', .4 + .45 * i / order.length); if (o.keepBg && k === bg) { L.push({ color: hex(C[k]), d: `M0 0H${W}V${H}H0Z`, nodes: 4, count: 1 }); return; } const up = new Set(order.slice(i)); let f = new Float32Array(N); for (let j = 0; j < N; j++) f[j] = up.has(id[j]) ? 1 : 0; f = lightBlur(f, 1.4 + o.smooth * 1.2); for (let j = 0; j < N; j++) f[j] -= .5 - o.weight * .3; const s = shape(f, hex(C[k])); if (s) L.push(s); });
    found = order.length; return L;
  }

  let found = 1;
  if (img !== KEEP?.img || !o.refit) { const shapes = o.colors > 1 ? flat() : ink(); KEEP = { img: { width: W, height: H, data: px }, shapes, specks, found }; tick('أحوّلها لمنحنيات', .88); KEEP.min = total(build(shapes, 0)); KEEP.max = total(build(shapes, 1)); }
  const layers = build(KEEP.shapes, o.detail ?? .55);
  return { w: W, h: H, layers, nodes: total(layers), min: KEEP.min, max: KEEP.max, specks: KEEP.specks, found: KEEP.found };
}
