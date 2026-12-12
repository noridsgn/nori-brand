// Week 13–19 Dec 2026 — Carousel N (Sat 19 Dec 18:30). 100% educational: last slide = save / follow / comment, no DM.
// «ألوانك وايد؟» the 60 · 30 · 10 colour rule · fictional juice shop «رمّانة». One gold element per slide.
const { t, render, fixLine, GOLD } = require('./lib2');
const path = require('path');
const AR = "'IBM Plex Sans Arabic'";
const CR = '#F6EBDD', GN = '#24503B', RD = '#C42A45', INK = '#1E2420', MUT = '#C9C6C0';
const BAD = '#E0533A', OK = '#7CC4A0';

// pomegranate juice glass
const glass = (s, juice = RD) => `<svg width="${s}" height="${s * 1.25}" viewBox="0 0 80 100" style="display:block;flex:none">
  <ellipse cx="40" cy="94" rx="26" ry="4" fill="#000" opacity=".15"/>
  <path d="M14 12 L66 12 L60 90 Q40 95 20 90 Z" fill="#fff" opacity=".55"/>
  <path d="M17 30 L63 30 L59.5 88 Q40 93 20.5 88 Z" fill="${juice}"/>
  <path d="M17 30 L63 30" stroke="#fff" stroke-width="2" opacity=".6"/>
  <rect x="44" y="2" width="5" height="40" rx="2.5" transform="rotate(14 46 22)" fill="${GN}"/>
  <circle cx="30" cy="50" r="2.4" fill="#fff" opacity=".45"/><circle cx="46" cy="62" r="2" fill="#fff" opacity=".4"/><circle cx="36" cy="74" r="1.8" fill="#fff" opacity=".35"/></svg>`;
const fruit = (s, c = RD) => `<svg width="${s}" height="${s}" viewBox="0 0 40 40" style="flex:none"><circle cx="20" cy="22" r="15" fill="${c}"/><path d="M15 8 L17 3 L20 7 L23 3 L25 8 Z" fill="${c}"/></svg>`;

// the post: c = {bg, block, title, accent, btn, logo}
function post(w, c) {
  const h = Math.round(w * 4 / 3), k = w / 400;
  return `<div style="width:${w}px;height:${h}px;background:${c.bg};position:relative;direction:rtl;box-shadow:0 24px 44px rgba(0,0,0,.4);overflow:hidden;flex:none">
  <div style="position:absolute;top:${28 * k}px;right:${28 * k}px;left:${28 * k}px;display:flex;justify-content:space-between;align-items:center">
    <div style="display:flex;align-items:center;gap:${8 * k}px">${fruit(26 * k, c.logo)}<span style="font:700 ${28 * k}px/1 ${AR};color:${c.logo}">رمّانة</span></div>
    <span style="font:600 ${13 * k}px/1 Inter;letter-spacing:.14em;color:${c.title};direction:ltr">RUMMANA</span></div>
  <div style="position:absolute;top:${84 * k}px;right:${28 * k}px;left:${28 * k}px;height:${250 * k}px;background:${c.block};border-radius:${18 * k}px;display:flex;align-items:flex-end;justify-content:center;padding-bottom:${18 * k}px">${glass(120 * k, c.juice || RD)}</div>
  <div style="position:absolute;top:${356 * k}px;right:${28 * k}px;left:${28 * k}px">
    <div style="font:700 ${40 * k}px/1.2 ${AR};color:${c.title}">عصير رمان</div>
    <div style="font:500 ${20 * k}px/1.5 ${AR};color:${c.sub || c.title};opacity:.8;margin-top:${6 * k}px">معصور قدامك، كل يوم</div></div>
  <div style="position:absolute;bottom:${28 * k}px;right:${28 * k}px;background:${c.btn};color:${c.btnTxt || '#fff'};font:600 ${20 * k}px/1 ${AR};padding:${12 * k}px ${22 * k}px;border-radius:${30 * k}px">طازج يومياً</div>
  ${c.extra ? c.extra(k) : ''}</div>`;
}
// bad: 4 strong colours fighting (a real-looking shop post, not a joke)
const BADC = { bg: '#F2B233', block: '#7B3FA0', title: '#C42A45', sub: '#24503B', btn: '#1F7FC4', logo: '#24503B',
  extra: k => `<div style="position:absolute;top:${100 * k}px;left:${44 * k}px;background:#C42A45;color:#fff;font:700 ${18 * k}px/1 ${AR};padding:${10 * k}px ${14 * k}px;border-radius:${10 * k}px">جديد</div>` };
const GOODC = { bg: CR, block: GN, title: GN, sub: INK, btn: RD, logo: GN, juice: '#8A2436' };
const EVERYC = { bg: CR, block: RD, title: RD, sub: RD, btn: RD, logo: RD };

const lab = (txt, col) => `<div style="display:flex;align-items:center;gap:12px;font:600 32px/1.3 ${AR};color:${col}"><span style="width:14px;height:14px;border-radius:50%;background:${col};flex:none"></span>${t(txt)}</div>`;
const N = [];

// 1 · hook: a real-looking busy post + its colour shares (all equal)
const share = (c, p, txt) => `<div style="display:flex;align-items:center;gap:18px;direction:rtl"><div style="width:${p * 3.2}px;height:44px;background:${c};border-radius:6px"></div><span style="font:600 24px/1 Inter;color:${MUT};direction:ltr">${txt}</span></div>`;
N.push(`
<div class="abs" style="right:80px;left:80px;top:200px">
  <div class="kick"><span class="ar">درس التصميم</span><span class="ln"></span><span class="en">Colour</span></div>
  <div class="big" style="margin-top:32px">ألوانك وايد…<br><span class="gold">والعين تضيع</span></div>
</div>
<div class="abs" style="right:80px;top:630px">${post(390, BADC)}</div>
<div class="abs" style="left:80px;top:650px;width:440px;display:flex;flex-direction:column;gap:22px">
  <div style="font:600 34px/1.4 ${AR};color:#F2F0EB">كم لون بهالبوست؟</div>
  ${share('#F2B233', 25, '25%')}${share('#7B3FA0', 25, '25%')}${share('#C42A45', 25, '25%')}${share('#1F7FC4', 25, '25%')}
  <div style="margin-top:12px">${lab('4 ألوان بنفس القوة', BAD)}</div>
  <div style="font:500 34px/50px ${AR};color:${MUT}">كلهم يصارخون… فمحد ينسمع.</div>
</div>`);

// 2 · the rule: one big proportion bar
const row = (n, c, ttl, txt) => `<div style="display:flex;align-items:center;gap:32px;padding:30px 0;border-top:1.5px solid #2C2C2C;direction:rtl">
  <div style="flex:none;width:132px;height:96px;border-radius:14px;background:${c};display:flex;align-items:center;justify-content:center;font:700 44px/1 Inter;color:${c === CR ? INK : '#fff'}">${n}</div>
  <div><div style="font:700 40px/1.3 ${AR}">${ttl}</div><div style="font:500 34px/1.5 ${AR};color:${MUT};margin-top:4px">${t(txt)}</div></div></div>`;
N.push(`
<div class="abs" style="right:80px;left:80px;top:200px">
  <div class="sub" style="font-size:34px">القاعدة</div>
  <div class="t" style="margin-top:8px">${t('60 · 30 · 10')}</div>
</div>
<div class="abs" style="right:80px;left:80px;top:440px;height:110px;display:flex;direction:rtl;border-radius:18px;overflow:hidden">
  <div style="flex:60;background:${CR}"></div><div style="flex:30;background:${GN}"></div><div style="flex:10;background:${RD}"></div>
</div>
<div class="abs" style="right:80px;left:80px;top:600px">
  ${row('60', CR, 'لون هادي', 'الخلفية والمساحات الكبيرة.')}
  ${row('30', GN, 'لون يدعمه', 'البلوكات والعناوين.')}
  ${row('10', RD, 'لون يشد العين', 'لشي واحد بس.')}
  <div style="border-top:1.5px solid #2C2C2C"></div>
</div>
<div class="abs" style="right:80px;left:80px;top:1176px">${fixLine('مو أرقام بالمسطرة: إحساس بالنسبة.')}</div>`);

// 3 · the 10 goes to one thing only
N.push(`
<div class="abs" style="right:80px;left:80px;top:200px">
  <div class="sub" style="font-size:34px">الأهم</div>
  <div class="t" style="margin-top:8px">${'اللون القوي لشي واحد'}</div>
  <div class="sub" style="margin-top:12px">لو الأحمر بكل مكان… ما يشد شي.</div>
</div>
<div class="abs" style="right:80px;left:80px;top:540px;display:flex;justify-content:space-between;direction:rtl">
  <div style="display:flex;flex-direction:column;gap:24px">${post(400, EVERYC)}${lab('الأحمر بكل مكان', BAD)}</div>
  <div style="display:flex;flex-direction:column;gap:24px">${post(400, GOODC)}${lab('الأحمر القوي على الزر بس', OK)}</div>
</div>
<div class="abs" style="right:80px;left:80px;top:1176px">${fixLine('اسأل: شنو الشي الوحيد اللي أبي العين تشوفه؟')}</div>`);

// 4 · apply: the fixed post with its swatches
const step = (n, c, txt) => `<div style="display:flex;align-items:flex-start;gap:22px;direction:rtl">
  <span style="flex:none;width:64px;height:64px;border-radius:14px;background:${c};color:${c === CR ? INK : '#fff'};font:700 26px/64px Inter;text-align:center">${n}</span>
  <span style="font:500 34px/50px ${AR}">${t(txt)}</span></div>`;
N.push(`
<div class="abs" style="right:80px;left:80px;top:200px">
  <div class="sub" style="font-size:34px">طبّقها</div>
  <div class="t" style="margin-top:8px">${t('3 خطوات على أي بوست')}</div>
</div>
<div class="abs" style="right:80px;top:480px">${post(390, GOODC)}</div>
<div class="abs" style="left:80px;top:560px;width:480px;display:flex;flex-direction:column;gap:56px">
  ${step('60', CR, 'خلفية هادية، مو لون صارخ.')}
  ${step('30', GN, 'لون البراند للبلوكات والعنوان.')}
  ${step('10', RD, 'لون قوي لشي واحد بس.')}
</div>
<div class="abs" style="right:80px;left:80px;top:1176px">${fixLine('نفس البراند، نفس الألوان… بس كل لون بمكانه.')}</div>`);

// 5 · save / follow / comment
const chip = x => `<span style="font:700 40px/1 ${AR};padding:26px 44px;border:2px solid #3A3A3A;border-radius:60px">${t(x)}</span>`;
N.push(`
<div class="abs" style="right:80px;left:80px;top:220px">
  <div class="kick"><span class="ar">سؤال</span><span class="ln"></span><span class="en">Your turn</span></div>
  <div class="big" style="margin-top:32px">انت كم لون<br>تستخدم بالبوست؟</div>
</div>
<div class="abs" style="right:80px;left:80px;top:640px;display:flex;gap:24px;direction:rtl">${chip('2')}${chip('3')}${chip('وايد 😅')}</div>
<div class="abs" style="right:80px;left:80px;top:800px;font:500 36px/56px ${AR};color:${MUT}">قول لي بالتعليقات.<br>والبوست الجاي، جرّب ${t('60 · 30 · 10')} وشوف الفرق.</div>
<div class="abs" style="right:80px;left:80px;top:1080px;display:flex;justify-content:space-between;align-items:center">
  <div style="border:2px solid ${GOLD};padding:26px 44px;font:700 38px/48px ${AR}">احفظه ← وتابع</div>
  <div style="text-align:left"><div style="font:600 32px/40px Inter;direction:ltr">@nori.dsgn</div><div style="font:400 26px/36px ${AR};color:#8A8A8A">«رمّانة» براند وهمي سويته للتوضيح</div></div>
</div>`);

render(N, path.join(__dirname, '../2026-12-19/N'), 'N');
