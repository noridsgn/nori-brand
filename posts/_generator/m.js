// Week 6–12 Dec 2026 — Carousel M (Sat 12 Dec 18:30). 100% educational: last slide = save / follow / comment, no DM.
// «مسافاتك عشوائية؟» a spacing scale · fictional manakish shop «زعتر». One gold element per slide.
const { t, render, fixLine, GOLD } = require('./lib2');
const path = require('path');
const AR = "'IBM Plex Sans Arabic'";
const IV = '#F2F0EB';
const GR = '#2F5D3A', DO = '#F4E6CC', TO = '#E0533A', BU = '#7A2632', MI = '#9FD3B5', INK = '#1F2A1F';
const RL = '#FF5C8A'; // redline pink (Figma-style measure)

// manakish: dough circle with thyme speckles
function man(s, top = GR) {
  let dots = '';
  const pts = [[30, 34], [52, 28], [68, 40], [40, 52], [60, 60], [28, 62], [48, 72], [70, 66], [38, 40], [56, 46]];
  pts.forEach(([x, y], i) => dots += `<circle cx="${x}" cy="${y}" r="${i % 3 ? 2.6 : 3.4}" fill="${top}" opacity=".85"/>`);
  return `<svg width="${s}" height="${s}" viewBox="0 0 100 100" style="display:block;flex:none">
    <circle cx="50" cy="52" r="44" fill="#000" opacity=".12"/>
    <circle cx="50" cy="50" r="44" fill="#E2B877"/><circle cx="50" cy="50" r="36" fill="#8C8A3A"/>
    <circle cx="50" cy="50" r="36" fill="${top}" opacity=".35"/>${dots}</svg>`;
}
const leaf = (s, c = GR) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" style="flex:none"><path d="M4 20 C4 9 11 4 20 4 C20 13 15 20 4 20Z" fill="${c}"/><path d="M4 20 L14 10" stroke="${DO}" stroke-width="1.6" stroke-linecap="round"/></svg>`;
const logo = (s, c = GR) => `<div style="display:flex;align-items:center;gap:${s * .25}px;direction:rtl">${leaf(s * .9, c)}<span style="font:700 ${s}px/1 ${AR};color:${c}">زعتر</span></div>`;

// redline marker: vertical gap of h px with the number beside it
const mark = (h, n, bad) => `<div style="position:relative;height:${h}px;width:100%">
  <div style="position:absolute;left:10px;top:0;bottom:0;width:2px;background:${bad ? RL : MI}"></div>
  <div style="position:absolute;left:4px;top:0;width:14px;height:2px;background:${bad ? RL : MI}"></div>
  <div style="position:absolute;left:4px;bottom:0;width:14px;height:2px;background:${bad ? RL : MI}"></div>
  <div style="position:absolute;left:22px;top:50%;transform:translateY(-50%);font:700 20px/1 Inter;color:#fff;background:${bad ? RL : '#2E7D5B'};padding:4px 8px;border-radius:6px;direction:ltr">${n}</div></div>`;

// the post card with gaps between its 4 blocks
function card(g, bad) {
  return `<div style="width:420px;background:${DO};padding:${g[0]}px 36px;display:flex;flex-direction:column;align-items:stretch;direction:rtl;box-shadow:0 24px 40px rgba(0,0,0,.35);position:relative">
    <div style="display:flex;justify-content:space-between;align-items:center">${logo(30)}<span style="font:600 16px/1 Inter;letter-spacing:.14em;color:${BU};direction:ltr">ZAATAR</span></div>
    ${mark(g[1], g[1], bad)}
    <div style="display:flex;justify-content:center">${man(190)}</div>
    ${mark(g[2], g[2], bad)}
    <div style="font:700 42px/1.15 ${AR};color:${INK}">منقوشة الصبح</div>
    ${mark(g[3], g[3], bad)}
    <div style="font:500 24px/1.4 ${AR};color:#5B5A45">زعتر · جبن · محمرة</div>
    ${mark(g[4], g[4], bad)}
    <div style="align-self:flex-start;background:${TO};color:#fff;font:600 22px/1 ${AR};padding:12px 20px;border-radius:30px">من <span class="n">6</span> الصبح</div>
  </div>`;
}

const head = (num, kick, title, sub) => `
<div class="abs" style="left:80px;top:180px;font:600 150px/150px Inter;color:#2A2A2A">${num}</div>
<div class="abs" style="right:80px;left:80px;top:200px">
  <div class="sub" style="font-size:34px">${kick}</div>
  <div class="t" style="margin-top:8px">${t(title)}</div>
  <div class="sub" style="font-size:36px;line-height:52px;margin-top:12px">${t(sub)}</div>
</div>`;

const M = [];

// 1 · hook: same post, random gaps vs a scale
M.push(`
<div class="abs" style="right:80px;left:80px;top:200px">
  <div class="kick"><span class="ar">درس التصميم</span><span class="ln"></span><span class="en">Spacing</span></div>
  <div class="big" style="margin-top:32px">مسافاتك عشوائية…<br><span class="gold">والعين تحس</span></div>
</div>
<div class="abs" style="right:80px;left:80px;top:610px;display:flex;gap:40px;direction:rtl">
  <div style="flex:1"><div class="lab"><span class="ar">قبل · على كيفك</span><span class="en">BEFORE</span></div>
    <div style="margin-top:28px;display:flex;justify-content:center">${card([30, 13, 27, 9, 34], 1)}</div></div>
  <div style="flex:1"><div class="lab on"><span class="ar">بعد · سلّم ثابت</span><span class="en">AFTER</span></div>
    <div style="margin-top:28px;display:flex;justify-content:center">${card([32, 24, 32, 8, 32], 0)}</div></div>
</div>`);

// 2 · 01 pick a scale
const step = (n, i) => `<div style="display:flex;flex-direction:column;align-items:center;gap:14px">
  <div style="width:${n * 3}px;height:${n * 3}px;background:${[MI, '#7CC4A0', '#4FA37E', '#2E7D5B', GR, '#1E4A2C'][i]};border-radius:6px"></div>
  <div style="font:700 34px/1 Inter">${n}</div></div>`;
M.push(head('01', 'السلّم', 'اختار سلّم مسافات', 'لا تحط مسافة على كيفك. اختار من لستة ثابتة.') + `
<div class="abs" style="right:80px;left:80px;top:520px;height:340px;background:#151A16;border-radius:24px;display:flex;align-items:flex-end;justify-content:space-around;padding:0 30px 44px;direction:ltr">
  ${[8, 16, 24, 32, 48, 64].map(step).join('')}
</div>
<div class="abs" style="right:80px;left:80px;top:880px;display:flex;align-items:center;gap:28px;direction:rtl">
  <span style="font:500 34px/1.4 ${AR};color:#C9C6C0">بدال:</span>
  ${['13', '27', '9', '22'].map(x => `<span style="font:600 38px/1 Inter;color:${RL};text-decoration:line-through;text-decoration-thickness:3px">${x}</span>`).join('')}
  <span style="font:500 34px/1.4 ${AR};color:#C9C6C0">أرقام ما لها سبب</span>
</div>
<div class="abs" style="right:80px;left:80px;top:990px;font:500 34px/52px ${AR};color:#C9C6C0">كل الأرقام من مضاعفات الـ <span class="n">8</span>، فتركب مع بعض وتبين مرتبة.</div>
<div class="abs" style="right:80px;left:80px;top:1176px">${fixLine('كل مسافة من السلّم: 8، 16، 24، 32، 48، 64.')}</div>`);

// 3 · 02 same relation = same gap (a row of menu items)
const item = (name, sub, inner, c) => `<div style="background:${DO};padding:16px;width:100%;direction:rtl">
  <div style="height:84px;background:${c};border-radius:10px;display:flex;align-items:center;justify-content:center">${man(64)}</div>
  <div style="height:${inner}px"></div>
  <div style="font:700 28px/1.2 ${AR};color:${INK}">${name}</div>
  <div style="font:500 20px/1.4 ${AR};color:#5B5A45;margin-top:4px">${sub}</div></div>`;
const rowItems = (gaps, inners) => `<div style="display:flex;align-items:flex-start;direction:rtl">
  ${item('زعتر', 'زيت زيتون', inners[0], '#CFE3C9')}<div style="flex:none;width:${gaps[0]}px"></div>
  ${item('جبن', 'عكاوي', inners[1], '#F6D2C7')}<div style="flex:none;width:${gaps[1]}px"></div>
  ${item('محمرة', 'فلفل وجوز', inners[2], '#EBC9CF')}</div>`;
M.push(head('02', 'القاعدة', 'نفس المسافة دايماً', 'بين الكروت رقم واحد، وداخل الكرت رقم واحد.') + `
<div class="abs" style="right:80px;left:80px;top:476px">
  <div class="lab"><span class="ar">قبل</span><span class="en">BEFORE</span></div>
  <div style="margin-top:24px">${rowItems([10, 44], [6, 26, 14])}</div>
  <div style="display:flex;justify-content:space-between;margin-top:10px;direction:ltr;font:600 22px/1 Inter;color:${RL}"><span>gap 44 · 10</span><span>inside 14 · 26 · 6</span></div>
  <div class="lab on" style="margin-top:28px"><span class="ar">بعد</span><span class="en">AFTER</span></div>
  <div style="margin-top:24px">${rowItems([24, 24], [16, 16, 16])}</div>
  <div style="display:flex;justify-content:space-between;margin-top:10px;direction:ltr;font:600 22px/1 Inter;color:${MI}"><span>gap 24 · 24</span><span>inside 16 · 16 · 16</span></div>
</div>
<div class="abs" style="right:80px;left:80px;top:1176px">${fixLine('نفس النوع من المسافة = نفس الرقم.')}</div>`);

// 4 · 03 applied: a full post with 3 numbers
const tag = (n, c) => `<span style="font:700 18px/1 Inter;color:#fff;background:${c};padding:4px 8px;border-radius:6px;direction:ltr">${n}</span>`;
M.push(head('03', 'طبّقها', '3 أرقام تمشّي البوست', 'الإطار، بين البلوكات، وداخل البلوك.') + `
<div class="abs" style="right:80px;top:510px;width:560px;height:620px;background:${GR};position:absolute;padding:64px;direction:rtl;box-shadow:0 30px 60px rgba(0,0,0,.45)">
  <div style="position:absolute;inset:0;border:64px solid rgba(255,92,138,.16)"></div>
  <div style="position:absolute;top:22px;right:24px">${tag(64, RL)}</div>
  <div style="position:relative;display:flex;flex-direction:column;height:100%">
    <div style="background:${DO};padding:16px;display:flex;justify-content:space-between;align-items:center;outline:2px dashed ${MI};outline-offset:-2px">${logo(30)}${tag(16, '#2E7D5B')}</div>
    <div style="height:32px;display:flex;align-items:center;justify-content:center">${tag(32, TO)}</div>
    <div style="flex:1;background:${DO};padding:16px;display:flex;align-items:center;gap:16px;outline:2px dashed ${MI};outline-offset:-2px">
      ${man(150)}<div><div style="font:700 40px/1.15 ${AR};color:${INK}">فطور<br>الجمعة</div><div style="height:16px"></div><div style="font:500 22px/1.4 ${AR};color:#5B5A45">من الفرن على طول</div></div></div>
    <div style="height:32px;display:flex;align-items:center;justify-content:center">${tag(32, TO)}</div>
    <div style="background:${TO};padding:16px;font:600 26px/1.2 ${AR};color:#fff;text-align:center">من <span class="n">6</span> الصبح لين <span class="n">11</span></div>
  </div>
</div>
<div class="abs" style="left:80px;top:640px;width:300px;display:flex;flex-direction:column;gap:40px;direction:rtl">
  ${[[64, 'الإطار', RL], [32, 'بين البلوكات', TO], [16, 'داخل كل بلوك', '#2E7D5B']].map(x => `<div style="display:flex;align-items:center;gap:18px"><span style="flex:none;width:92px;text-align:center;font:700 40px/56px Inter;color:#fff;background:${x[2]};border-radius:10px">${x[0]}</span><span style="font:600 32px/1.3 ${AR}">${x[1]}</span></div>`).join('')}
  <div style="font:500 30px/46px ${AR};color:#C9C6C0">العلاقة أبعد = رقم أكبر.</div>
</div>
<div class="abs" style="right:80px;left:80px;top:1176px">${fixLine('الإطار 64، بين البلوكات 32، داخل البلوك 16.')}</div>`);

// 5 · save: checklist + ask
const chk = (n, txt, raw) => `<div style="display:flex;align-items:center;gap:24px;padding:28px 0;border-top:1.5px solid #2C2C2C">
  <span style="flex:none;width:52px;height:52px;border-radius:50%;background:#1C2A20;color:${MI};font:700 26px/52px Inter;text-align:center">${n}</span>
  <span style="font:500 36px/50px ${AR}">${raw ? txt : t(txt)}</span></div>`;
M.push(`
<div class="abs" style="right:80px;left:80px;top:210px">
  <div class="kick"><span class="ar">احفظها</span><span class="ln"></span><span class="en">Save this</span></div>
  <div class="t" style="margin-top:24px">قبل لا تبدي التصميم</div>
  <div class="sub" style="margin-top:12px">تحط المسافات بالعين ولا بسلّم؟ قول لي بالكومنت.</div>
</div>
<div class="abs" style="right:80px;left:80px;top:530px">
  ${chk(1, 'اختار السلّم: 8، 16، 24، 32، 48، 64')}
  ${chk(2, 'كل مسافة من السلّم بس، بدون أرقام بالعين')}
  ${chk(3, 'نفس العلاقة، نفس الرقم')}
  ${chk(4, 'بفيجما: خل الـ <span class="n">Big nudge</span> على <span class="n">8</span>', 1)}
  <div style="border-top:1.5px solid #2C2C2C"></div>
</div>
<div class="abs" style="right:80px;left:80px;top:1100px;display:flex;justify-content:space-between;align-items:center">
  <div style="border:2px solid ${GOLD};padding:26px 44px;font:700 38px/48px ${AR}">احفظه ← وتابع</div>
  <div style="text-align:left"><div style="font:600 32px/40px Inter;direction:ltr">@nori.dsgn</div><div style="font:400 26px/36px ${AR};color:#8A8A8A">«زعتر» براند وهمي سويته للتوضيح</div></div>
</div>`);

render(M, path.join(__dirname, '../2026-12-12/M'), 'M');
