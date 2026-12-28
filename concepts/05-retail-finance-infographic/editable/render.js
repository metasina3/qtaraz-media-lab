#!/usr/bin/env node
'use strict';
const fs = require('fs');
const path = require('path');

const HERE = __dirname;
const ROOT = path.resolve(HERE, '..');
const OUT = path.join(ROOT, 'output');
const spec = JSON.parse(fs.readFileSync(path.join(HERE, 'design-spec.json'), 'utf8'));
const C = spec.palette;

function loadPlaywright() {
  const candidates = [
    process.env.PLAYWRIGHT_MODULE,
    'playwright',
    'playwright-core',
    '/usr/local/lib/pnpm/5/.pnpm/playwright-core@1.59.1/node_modules/playwright-core',
    '/usr/local/lib/pnpm/5/.pnpm/playwright@1.63.0-alpha-2026-08-31/node_modules/playwright'
  ].filter(Boolean);
  for (const c of candidates) {
    try { return require(c); } catch (e) { if (e.code !== 'MODULE_NOT_FOUND') throw e; }
  }
  throw new Error('Playwright not found. Install playwright or set PLAYWRIGHT_MODULE.');
}

const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fa = n => String(n).replace(/\d/g, d => '۰۱۲۳۴۵۶۷۸۹'[d]);

function fontCss() {
  const dirs = [
    process.env.VAZIRMATN_DIR,
    path.join(HERE, 'fonts'),
    path.resolve(HERE, spec.font.directory)
  ].filter(Boolean);
  const dir = dirs.find(d => Object.values(spec.font.files).every(f => fs.existsSync(path.join(d, f))));
  if (!dir) throw new Error('Vazirmatn fonts not found. Set VAZIRMATN_DIR or place fonts in editable/fonts.');
  return Object.entries(spec.font.files).map(([weight, file]) => {
    const b64 = fs.readFileSync(path.join(dir, file)).toString('base64');
    return '@font-face{font-family:"Vazirmatn";font-style:normal;font-weight:' + weight + ';src:url(data:font/ttf;base64,' + b64 + ') format("truetype");}';
  }).join('\n');
}

function text(x, y, value, size = 30, fill = C.navy, weight = 700, extra = '') {
  return '<text x="' + x + '" y="' + y + '" text-anchor="middle" direction="rtl" font-family="Vazirmatn" font-size="' + size + '" font-weight="' + weight + '" fill="' + fill + '" ' + extra + '>' + esc(value) + '</text>';
}

function receiptPath(w, h, tooth = 16) {
  const n = Math.round(w / (tooth * 2));
  const step = w / n;
  let d = 'M0 0';
  for (let i = 0; i < n; i++) {
    d += ' L' + (i * step + step / 2).toFixed(2) + ' 10 L' + ((i + 1) * step).toFixed(2) + ' 0';
  }
  d += ' L' + w + ' ' + h;
  for (let i = n - 1; i >= 0; i--) {
    d += ' L' + (i * step + step / 2).toFixed(2) + ' ' + (h - 10) + ' L' + (i * step).toFixed(2) + ' ' + h;
  }
  return d + ' Z';
}

function storeIcon(color, stroke = 3) {
  return '<g fill="none" stroke="' + color + '" stroke-width="' + stroke + '" stroke-linecap="round" stroke-linejoin="round">' +
    '<path d="M-30 -8 L-23 -28 H23 L30 -8 Z"/>' +
    '<path d="M-30 -8 Q-30 4 -20 4 Q-10 4 -10 -8 Q-10 4 0 4 Q10 4 10 -8 Q10 4 20 4 Q30 4 30 -8"/>' +
    '<path d="M-24 6 V28 H24 V6"/><path d="M-7 28 V13 H8 V28"/></g>';
}

function receipt(x, y, w, h, rot, kind, label) {
  const blue = kind === 'blue' || kind === 'blueplain';
  const back = kind === 'back' || kind === 'blueplain';
  const fill = blue ? C.blue : back ? '#CBD5E1' : C.white;
  const ink = blue ? '#DBEAFE' : back ? '#94A3B8' : '#CBD5E1';
  const strong = blue ? C.white : back ? '#64748B' : C.navy;
  let s = '<g transform="translate(' + x + ' ' + y + ') rotate(' + rot + ' ' + (w/2) + ' ' + (h/2) + ')">';
  s += '<path d="' + receiptPath(w,h) + '" fill="' + fill + '" filter="url(#shadow)"/>';
  if (back) {
    // Abstract receipt lines on the exposed outer edges; no obscured lettering.
    for (let i=0;i<5;i++) {
      const yy=150+i*43;
      const len=i%2===0?92:68;
      const x=blue ? w-30-len : 30;
      s += '<rect x="'+x+'" y="'+yy+'" width="'+len+'" height="11" rx="5.5" fill="'+ink+'"/>';
    }
  }
  if (!back) {
    s += '<g transform="translate(' + (w/2) + ' 66)">' + storeIcon(blue ? C.white : C.blue, 3.2) + '</g>';
    s += text(w/2, 143, label, 32, strong, 700);
    s += '<path d="M28 170 H' + (w-28) + '" stroke="' + (blue ? '#93B4F5' : '#CBD5E1') + '" stroke-width="2" stroke-dasharray="7 7"/>';
    const rows = 3;
    for (let i=0; i<rows; i++) {
      const yy = 198 + i*43;
      const len = [112, 88, 126][i];
      s += '<rect x="' + (w-28-len) + '" y="' + yy + '" width="' + len + '" height="12" rx="6" fill="' + ink + '"/>';
      s += '<rect x="28" y="' + yy + '" width="48" height="12" rx="6" fill="' + ink + '"/>';
    }
    s += '<path d="M28 326 H' + (w-28) + '" stroke="' + (blue ? '#93B4F5' : '#CBD5E1') + '" stroke-width="2" stroke-dasharray="7 7"/>';
    s += '<rect x="' + (w-28-92) + '" y="350" width="92" height="15" rx="7.5" fill="' + strong + '"/>';
    s += '<rect x="28" y="350" width="62" height="15" rx="7.5" fill="' + (blue ? C.white : C.blue) + '"/>';
  }
  return s + '</g>';
}

function banknote(x, y, w, h, fill, stroke, detail) {
  return '<g transform="translate(' + x + ' ' + y + ')">' +
    '<rect width="' + w + '" height="' + h + '" rx="10" fill="' + fill + '" stroke="' + stroke + '" stroke-width="2"/>' +
    '<rect x="9" y="9" width="' + (w-18) + '" height="' + (h-18) + '" rx="5" fill="none" stroke="' + detail + '" stroke-width="1.8"/>' +
    '<circle cx="' + (w/2) + '" cy="' + (h/2) + '" r="' + (h*0.23) + '" fill="none" stroke="' + detail + '" stroke-width="2.4"/>' +
    '<circle cx="25" cy="' + (h/2) + '" r="4" fill="' + detail + '"/>' +
    '<circle cx="' + (w-25) + '" cy="' + (h/2) + '" r="4" fill="' + detail + '"/>' +
    '</g>';
}

function defs() {
  return '<defs>' +
    '<filter id="shadow" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="0" dy="16" stdDeviation="16" flood-color="#020817" flood-opacity=".28"/></filter>' +
    '<filter id="soft" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#0F1E3A" flood-opacity=".10"/></filter>' +
    '<pattern id="dotsDark" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.4" fill="#FFFFFF" opacity=".10"/></pattern>' +
    '<pattern id="dotsLight" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.4" fill="#0F1E3A" opacity=".09"/></pattern>' +
    '<pattern id="hatch" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="16" height="16" fill="#E2E8F0"/><line x1="0" y1="0" x2="0" y2="16" stroke="#94A3B8" stroke-width="6"/></pattern>' +
    '<linearGradient id="blueGrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2563EB"/><stop offset="1" stop-color="#1D4ED8"/></linearGradient>' +
    '</defs>';
}

function svg(w, h, body, label) {
  return '<svg xmlns="http://www.w3.org/2000/svg" width="' + w + '" height="' + h + '" viewBox="0 0 ' + w + ' ' + h + '" role="img" aria-label="' + esc(label) + '">' + defs() + body + '</svg>';
}

function coverDiagram(s) {
  const L = s.labels;
  let b = '<rect width="936" height="716" rx="32" fill="' + C.navy + '"/>';
  b += '<clipPath id="coverClip"><rect width="936" height="716" rx="32"/></clipPath><g clip-path="url(#coverClip)">';
  b += '<rect width="936" height="716" fill="url(#dotsDark)"/>';

  // Fanned receipts across the upper half.
  b += '<circle cx="468" cy="222" r="218" fill="#14284A"/>';
  b += '<circle cx="468" cy="222" r="270" fill="none" stroke="#2A3B59" stroke-width="2"/>';

  b += '<g transform="translate(74 164) rotate(-12 110 60)">' + banknote(0,0,236,126,'#E8EDF3','#E8EDF3','#94A3B8') + '</g>';
  b += '<g transform="translate(630 154) rotate(12 110 60)">' + banknote(0,0,236,126,'#E8EDF3','#E8EDF3','#94A3B8') + '</g>';

  const fan = (cx, cy, rot, kind) =>
    '<g transform="translate(' + cx + ' ' + cy + ') rotate(' + rot + ') scale(.86) translate(-147 -207)">' +
    receipt(0,0,294,414,0,kind,L.receipt) + '</g>';
  b += fan(650,224,12,'blueplain');
  b += fan(286,224,-12,'back');
  b += fan(468,216,0,'white');

  // Lower comparison band.
  b += '<rect x="0" y="432" width="936" height="284" fill="#F8FAFC"/>';

  // Labels on the right; bars share a right-hand baseline and extend left.
  b += '<text x="888" y="510" text-anchor="start" direction="rtl" font-family="Vazirmatn" font-size="30" font-weight="700" fill="' + C.navy + '">' + esc(L.incoming) + '</text>';
  b += '<text x="888" y="638" text-anchor="start" direction="rtl" font-family="Vazirmatn" font-size="30" font-weight="700" fill="' + C.navy + '">' + esc(L.remaining) + '</text>';

  const segments = (count, y, color) => {
    let out='';
    const right=660, w=92, gap=10;
    for(let i=0;i<count;i++){
      const x=right-w-i*(w+gap);
      out += '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="66" rx="9" fill="'+color+'"/>';
      out += '<circle cx="'+(x+w/2)+'" cy="'+(y+33)+'" r="12" fill="none" stroke="'+(color===C.blue?'#BFDBFE':'#64748B')+'" stroke-width="2.5"/>';
      out += '<path d="M'+(x+12)+' '+(y+20)+' V'+(y+46)+' M'+(x+w-12)+' '+(y+20)+' V'+(y+46)+'" stroke="'+(color===C.blue?'#BFDBFE':'#64748B')+'" stroke-width="2.5" stroke-linecap="round"/>';
    }
    return out;
  };
  b += segments(6,467,C.navy);
  b += segments(2,595,C.blue);
  // Dashed remainder indicates the difference without assigning a numeric value.
  b += '<rect x="58" y="595" width="388" height="66" rx="9" fill="none" stroke="#CBD5E1" stroke-width="2" stroke-dasharray="8 8"/>';

  b += '</g><rect x="1" y="1" width="934" height="714" rx="31" fill="none" stroke="#2A3B59" stroke-width="2"/>';
  return svg(936,716,b,'رسیدهای فروش و مقایسه مفهومی پول ورودی و پول باقی‌مانده');
}

function salesDiagram(s) {
  const L = s.labels;
  let b = '<rect width="936" height="790" rx="32" fill="' + C.navy + '"/>';
  b += '<clipPath id="salesClip"><rect width="936" height="790" rx="32"/></clipPath><g clip-path="url(#salesClip)">';
  b += '<rect width="936" height="790" fill="url(#dotsDark)"/>';
  b += '<circle cx="468" cy="480" r="292" fill="#132544"/>';
  b += '<circle cx="468" cy="480" r="350" fill="none" stroke="#2A3B59" stroke-width="2"/>';

  // Incoming paths from goods (right) and services (left), both entering the till.
  b += '<path d="M700 164 V211 Q700 239 670 239 H490 Q462 239 462 267 V292" fill="none" stroke="#93C5FD" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>';
  b += '<path d="M236 164 V211 Q236 239 266 239 H296 Q324 239 324 267 V292" fill="none" stroke="#93C5FD" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>';
  b += '<path d="M447 278 L462 296 L477 278" fill="none" stroke="#93C5FD" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>';
  b += '<path d="M309 278 L324 296 L339 278" fill="none" stroke="#93C5FD" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>';

  // Source cards.
  b += '<rect x="532" y="48" width="344" height="116" rx="22" fill="#F8FAFC"/>';
  b += '<rect x="60" y="48" width="344" height="116" rx="22" fill="#F8FAFC"/>';

  // Goods icon: parcel.
  b += '<rect x="782" y="68" width="76" height="76" rx="16" fill="' + C.bluePale + '"/>';
  b += '<g transform="translate(820 106)" fill="none" stroke="' + C.blue + '" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"><path d="M0 -25 L24 -13 V15 L0 27 L-24 15 V-13 Z"/><path d="M-24 -13 L0 0 L24 -13 M0 0 V27 M-12 -19 L12 -6 V8"/></g>';
  b += text(663, 118, L.goods, 34, C.navy, 700);

  // Services icon: customer service / person.
  b += '<rect x="310" y="68" width="76" height="76" rx="16" fill="' + C.bluePale + '"/>';
  b += '<g transform="translate(348 106)" fill="none" stroke="' + C.blue + '" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"><circle cx="-8" cy="-13" r="10"/><path d="M-27 23 V17 Q-27 3 -8 3 Q11 3 11 17 V23"/><path d="M10 -22 Q24 -20 24 -9 Q24 0 13 2"/><path d="M20 9 Q30 12 30 23"/></g>';
  b += text(190, 118, L.services, 34, C.navy, 700);

  // Side incoming arrows toward the register.
  b += '<g fill="none" stroke="#93C5FD" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">';
  b += '<path d="M856 493 H766"/><path d="M786 473 L764 493 L786 513"/>';
  b += '<path d="M80 493 H170"/><path d="M150 473 L172 493 L150 513"/>';
  b += '</g>';
  b += '<g transform="translate(0 0)">';
  b += '<g transform="rotate(-8 842 405)">' + banknote(784, 371, 116, 66, '#F8FAFC', '#F8FAFC', '#94A3B8') + '</g>';
  b += '<g transform="rotate(8 94 405)">' + banknote(36, 371, 116, 66, '#F8FAFC', '#F8FAFC', '#94A3B8') + '</g>';
  b += '</g>';

  // Cash register illustration.
  b += '<ellipse cx="468" cy="724" rx="294" ry="20" fill="#071020" opacity=".65"/>';

  // Receipt emerging from printer.
  b += '<g transform="translate(566 314) rotate(7 65 80)"><path d="' + receiptPath(132, 166, 11) + '" fill="#F8FAFC"/>';
  b += '<rect x="24" y="32" width="84" height="9" rx="4.5" fill="#94A3B8"/><rect x="42" y="54" width="66" height="9" rx="4.5" fill="#CBD5E1"/><rect x="24" y="76" width="84" height="9" rx="4.5" fill="#CBD5E1"/><rect x="55" y="98" width="53" height="9" rx="4.5" fill="#CBD5E1"/></g>';

  // Display stand and screen.
  b += '<path d="M354 424 H414 L426 470 H342 Z" fill="#CBD5E1"/>';
  b += '<rect x="270" y="310" width="246" height="132" rx="18" fill="#F8FAFC"/>';
  b += '<rect x="284" y="324" width="218" height="104" rx="10" fill="' + C.blue + '"/>';
  // Abstract incoming-money symbol, not a software interface.
  b += '<g transform="translate(393 376) scale(1.2)">' + storeIcon('#FFFFFF',3.5) + '</g>';

  // Register body.
  b += '<path d="M266 451 H660 Q678 451 688 468 L738 548 H198 L244 468 Q251 451 266 451 Z" fill="#E8EDF3"/>';
  b += '<path d="M198 548 H738 V590 Q738 604 722 604 H214 Q198 604 198 590 Z" fill="#CBD5E1"/>';
  b += '<path d="M198 548 H738" stroke="#FFFFFF" stroke-width="3"/>';

  // Keypad.
  for (let r=0; r<3; r++) {
    for (let c=0; c<4; c++) {
      const x = 286 + c*65 - r*12;
      const y = 467 + r*25;
      b += '<path d="M' + x + ' ' + y + ' h45 l-4 16 h-49 Z" fill="' + C.navy + '"/>';
    }
  }
  b += '<path d="M558 467 H650 L658 482 H554 Z" fill="' + C.blue + '"/>';
  b += '<path d="M552 492 H660 L668 508 H548 Z" fill="' + C.blue + '"/>';
  b += '<path d="M546 517 H670 L678 533 H542 Z" fill="' + C.navy + '"/>';

  // Open drawer.
  b += '<path d="M214 600 H722 L768 662 H168 Z" fill="#071020" stroke="#CBD5E1" stroke-width="3" stroke-linejoin="round"/>';
  // Banknotes inside drawer.
  for (let i=0; i<3; i++) {
    const x = 220 + i*132;
    b += '<path d="M' + (x+12) + ' 610 H' + (x+112) + ' L' + (x+120) + ' 651 H' + x + ' Z" fill="' + (i===1 ? '#BFDBFE' : '#F8FAFC') + '"/>';
    b += '<path d="M' + (x+52) + ' 610 H' + (x+72) + ' L' + (x+74) + ' 651 H' + (x+50) + ' Z" fill="' + C.blue + '"/>';
  }
  // Coins.
  for (let i=0; i<2; i++) {
    b += '<ellipse cx="' + (646+i*55) + '" cy="633" rx="21" ry="12" fill="#E2E8F0" stroke="#94A3B8" stroke-width="2"/>';
    b += '<ellipse cx="' + (646+i*55) + '" cy="632" rx="12" ry="6" fill="none" stroke="#94A3B8" stroke-width="2"/>';
  }
  b += '<rect x="168" y="660" width="600" height="62" rx="12" fill="#F8FAFC"/>';
  b += '<rect x="414" y="680" width="108" height="18" rx="9" fill="#CBD5E1"/>';
  b += '</g>';
  return svg(936,790,b,'ورود پول حاصل از فروش کالا و خدمات به صندوق فروشگاه');
}

function profitDiagram(s) {
  const L = s.labels;
  let b = '<rect width="936" height="790" rx="32" fill="' + C.white + '"/>';
  b += '<rect x="1" y="1" width="934" height="788" rx="31" fill="none" stroke="' + C.line + '" stroke-width="2"/>';

  // Equation across the top, read right to left.
  b += '<rect x="664" y="42" width="224" height="112" rx="20" fill="' + C.navy + '"/>';
  b += '<rect x="356" y="42" width="224" height="112" rx="20" fill="#E8EDF3"/>';
  b += '<rect x="48" y="42" width="224" height="112" rx="20" fill="' + C.blue + '"/>';
  b += text(776, 113, L.revenue, 40, C.white, 800);
  b += text(468, 113, L.expenses, 40, C.navy, 800);
  b += text(160, 113, L.profit, 40, C.white, 800);
  b += '<path d="M606 98 H638" stroke="' + C.navy + '" stroke-width="6" stroke-linecap="round"/>';
  b += '<path d="M298 87 H330 M298 109 H330" stroke="' + C.navy + '" stroke-width="6" stroke-linecap="round"/>';
  b += '<path d="M48 190 H888" stroke="' + C.line + '" stroke-width="2"/>';

  // Qualitative waterfall. Heights are illustrative only.
  const base = 650, top = 258, mid = 474;
  const rx = 664, ex = 356, px = 48, w = 224;

  // Connector lines.
  b += '<path d="M' + rx + ' ' + top + ' H' + (ex+w) + '" stroke="#64748B" stroke-width="3" stroke-dasharray="8 8"/>';
  b += '<path d="M' + ex + ' ' + mid + ' H' + (px+w) + '" stroke="#64748B" stroke-width="3" stroke-dasharray="8 8"/>';

  // Revenue.
  b += '<rect x="' + rx + '" y="' + top + '" width="' + w + '" height="' + (base-top) + '" rx="10" fill="' + C.navy + '"/>';

  // Expenses: removed upper portion.
  b += '<rect x="' + ex + '" y="' + top + '" width="' + w + '" height="' + (mid-top) + '" rx="10" fill="url(#hatch)" stroke="#64748B" stroke-width="2"/>';
  b += '<path d="M' + rx + ' ' + mid + ' H' + (rx+w) + '" stroke="#F8FAFC" stroke-width="3"/>';
  b += '<path d="M' + rx + ' ' + mid + ' H' + (ex+w) + '" stroke="#64748B" stroke-width="3" stroke-dasharray="8 8"/>';

  // Profit.
  b += '<rect x="' + px + '" y="' + mid + '" width="' + w + '" height="' + (base-mid) + '" rx="10" fill="' + C.blue + '"/>';

  // Symbols inside chart.
  b += '<circle cx="776" cy="366" r="43" fill="#1C3155"/>';
  b += '<g transform="translate(776 366) scale(.85)">' + storeIcon('#FFFFFF',3.5) + '</g>';
  b += '<circle cx="776" cy="562" r="43" fill="#1C3155"/>';
  b += '<g transform="translate(776 562)" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><rect x="-23" y="-15" width="46" height="30" rx="5"/><circle cx="0" cy="0" r="7"/></g>';

  b += '<circle cx="468" cy="366" r="43" fill="' + C.white + '"/>';
  b += '<path d="M447 366 H489" stroke="' + C.navy + '" stroke-width="5" stroke-linecap="round"/>';

  b += '<circle cx="160" cy="562" r="43" fill="#1D4ED8"/>';
  b += '<g transform="translate(160 562)" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><rect x="-23" y="-15" width="46" height="30" rx="5"/><circle cx="0" cy="0" r="7"/></g>';

  b += '<path d="M32 650 H904" stroke="' + C.navy + '" stroke-width="3" stroke-linecap="round"/>';
  b += text(776, 716, L.revenue, 36, C.navy, 700);
  b += text(468, 716, L.expenses, 36, C.navy, 700);
  b += text(160, 716, L.profit, 36, C.blue, 800);
  return svg(936,790,b,'درآمد منهای هزینه‌ها برابر سود؛ نمودار مفهومی بدون عدد');
}

function coin(cx, cy, r) {
  return '<g><ellipse cx="' + cx + '" cy="' + (cy+10) + '" rx="' + r + '" ry="' + r + '" fill="#94A3B8"/>' +
    '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="2"/>' +
    '<circle cx="' + cx + '" cy="' + cy + '" r="' + (r-13) + '" fill="none" stroke="#94A3B8" stroke-width="2.5"/>' +
    '<circle cx="' + cx + '" cy="' + cy + '" r="' + (r*0.25) + '" fill="none" stroke="#64748B" stroke-width="3"/></g>';
}

function liquidityDiagram(s) {
  const L = s.labels;
  let b = '<rect width="936" height="540" rx="32" fill="' + C.navy + '"/>';
  b += '<clipPath id="liqClip"><rect width="936" height="540" rx="32"/></clipPath><g clip-path="url(#liqClip)">';
  b += '<rect width="936" height="540" fill="url(#dotsDark)"/>';

  // Right side: available cash in an open wallet.
  b += '<g transform="translate(0 18)">';
  b += '<circle cx="650" cy="252" r="204" fill="#14284A"/>';
  b += '<circle cx="650" cy="252" r="238" fill="none" stroke="#2A3B59" stroke-width="2"/>';

  // Banknotes protruding from wallet.
  b += '<g transform="rotate(-13 620 180)">' + banknote(490, 66, 270, 150, '#BFDBFE', '#BFDBFE', '#2563EB') + '</g>';
  b += '<g transform="rotate(8 680 170)">' + banknote(550, 48, 270, 150, '#F8FAFC', '#F8FAFC', '#64748B') + '</g>';

  // Wallet back.
  b += '<rect x="452" y="151" width="394" height="272" rx="34" fill="#1D4ED8"/>';
  // Wallet front.
  b += '<path d="M452 205 Q452 181 478 181 H820 Q846 181 846 207 V397 Q846 429 812 429 H486 Q452 429 452 397 Z" fill="' + C.blue + '" filter="url(#shadow)"/>';
  b += '<rect x="470" y="199" width="358" height="212" rx="22" fill="none" stroke="#93C5FD" stroke-width="2.5" stroke-dasharray="9 8"/>';
  // Clasp on left.
  b += '<path d="M452 259 H535 Q554 259 554 278 V333 Q554 352 535 352 H452 Z" fill="#F8FAFC"/>';
  b += '<circle cx="520" cy="305" r="12" fill="' + C.navy + '"/>';

  // Coins at lower right.
  b += text(692, 310, L.available, 34, C.white, 800);
  b += coin(833, 382, 48);
  b += coin(762, 414, 34);

  b += '</g>';

  // Divider.
  b += '<path d="M398 64 V476" stroke="#2A3B59" stroke-width="2"/>';

  // Left: conceptual distinction.
  b += '<rect x="48" y="54" width="304" height="164" rx="22" fill="#F8FAFC"/>';
  b += '<g transform="translate(200 105)" fill="none" stroke="' + C.navy + '" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M-27 24 V4 H-10 V24 Z M-4 24 V-12 H13 V24 Z M19 24 V-27 H36 V24 Z" transform="translate(-4 0)"/></g>';
  b += text(200, 184, L.profit, 40, C.navy, 800);

  // Comparison symbol; the body text explains that the two are not always equal.
  b += '<circle cx="200" cy="270" r="36" fill="' + C.blue + '"/>';
  b += '<g transform="translate(200 270)" fill="none" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M-17 -8 H17 M8 -17 L17 -8 L8 1"/><path d="M17 10 H-17 M-8 1 L-17 10 L-8 19"/></g>';

  b += '<rect x="48" y="322" width="304" height="164" rx="22" fill="#F8FAFC"/>';
  b += '<g transform="translate(200 372)" fill="none" stroke="' + C.blue + '" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><rect x="-32" y="-21" width="64" height="43" rx="8"/><path d="M10 -8 H32 V10 H10 Q3 10 3 1 Q3 -8 10 -8 Z"/><circle cx="14" cy="1" r="1.5" fill="' + C.blue + '"/></g>';
  b += text(200, 452, L.liquidity, 40, C.navy, 800);

  b += '</g><rect x="1" y="1" width="934" height="538" rx="31" fill="none" stroke="#2A3B59" stroke-width="2"/>';
  return svg(936,540,b,'پول در دسترس کسب‌وکار و تفاوت مفهومی سود و نقدینگی');
}

function css() {
  const g = spec.grid;
  return fontCss() + '\n' +
  '*{box-sizing:border-box;margin:0;padding:0}' +
  'html,body{width:1080px;height:1350px;overflow:hidden}' +
  'body{font-family:Vazirmatn,sans-serif;direction:rtl;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision;font-kerning:normal}' +
  '.slide{position:relative;width:1080px;height:1350px;overflow:hidden;background:' + C.offwhite + ';color:' + C.navy + '}' +
  '.dark{background:' + C.deep + ';color:' + C.white + '}' +
  '.header{position:absolute;top:' + g.marginTop + 'px;right:' + g.marginX + 'px;left:' + g.marginX + 'px;height:76px;display:flex;align-items:flex-start;justify-content:space-between;border-bottom:2px solid ' + C.line + '}' +
  '.dark .header{border-color:' + C.darkLine + '}' +
  '.series{display:flex;align-items:center;gap:14px;font-size:25px;font-weight:700;line-height:1.5}' +
  '.series:before{content:"";display:block;width:12px;height:28px;border-radius:3px;background:' + C.blue + '}' +
  '.counter{font-size:25px;font-weight:500;line-height:1.5;color:' + C.slate + ';display:flex;gap:8px;align-items:center}' +
  '.dark .counter{color:' + C.darkMuted + '}' +
  '.heading{position:absolute;top:148px;right:' + g.marginX + 'px;left:' + g.marginX + 'px}' +
  'h1{font-size:96px;line-height:1.28;font-weight:800;letter-spacing:0;margin:0}' +
  'h1 .line{display:block;white-space:nowrap}' +
  '.body{margin-top:8px;font-size:36px;line-height:1.5;font-weight:500;color:' + C.slate + '}' +
  '.dark .body{color:' + C.darkMuted + '}' +
  '.body .line{display:block;white-space:nowrap}' +
  '.diagram{position:absolute;right:' + g.marginX + 'px;left:' + g.marginX + 'px}' +
  '.diagram svg{display:block;width:100%;height:auto}' +
  '.footer{position:absolute;bottom:' + g.marginBottom + 'px;right:' + g.marginX + 'px;left:' + g.marginX + 'px;height:64px;border-top:2px solid ' + C.line + ';display:flex;align-items:flex-end;justify-content:space-between}' +
  '.dark .footer{border-color:' + C.darkLine + '}' +
  '.dots{display:flex;align-items:center;gap:12px;height:36px;direction:rtl}' +
  '.dot{display:block;width:12px;height:12px;border-radius:99px;background:#CBD5E1}' +
  '.dark .dot{background:#475569}' +
  '.dot.active{width:42px;background:' + C.blue + '}' +
  '.dark .dot.active{background:#60A5FA}' +
  '.footer-left{display:flex;align-items:center;gap:24px;height:36px;font-size:23px;font-weight:500;color:' + C.slate + '}' +
  '.dark .footer-left{color:' + C.darkMuted + '}' +
  '.swipe{display:flex;align-items:center;gap:10px;color:' + C.navy + ';font-weight:700}' +
  '.dark .swipe{color:' + C.white + '}' +
  '.sep{width:2px;height:24px;background:' + C.line + '}' +
  '.dark .sep{background:' + C.darkLine + '}' +
  '.cover .heading{top:160px}' +
  '.cover h1{font-size:100px;line-height:1.34}' +
  '.cover h1 .highlight{color:#93C5FD}' +
  '.cta{position:absolute;right:' + g.marginX + 'px;left:' + g.marginX + 'px;top:1000px;height:204px;background:' + C.blue + ';border-radius:28px;padding:26px 32px 28px;color:white;text-align:center}' +
  '.cta h2{font-size:38px;line-height:1.5;font-weight:800;white-space:nowrap}' +
  '.choices{display:flex;gap:16px;margin-top:18px}' +
  '.choice{flex:1;height:58px;border:1.5px solid rgba(255,255,255,.55);border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:27px;font-weight:700;line-height:1.4}';
}

function buildHtml(s) {
  const diagrams = [coverDiagram, salesDiagram, profitDiagram, liquidityDiagram];
  const diagram = diagrams[s.order-1](s);
  const tops = spec.slides.map(item => item.diagramTop);
  // Inner slides share a consistent heading area.
  const title = s.titleLines.map((line,i) => '<span class="line' + (s.highlightLine===i ? ' highlight' : '') + '">' + esc(line) + '</span>').join('');
  const body = s.bodyLines ? '<p class="body">' + s.bodyLines.map(l => '<span class="line">' + esc(l) + '</span>').join('') + '</p>' : '';
  const dots = spec.slides.map((d,i) => '<span class="dot' + (i===s.order-1?' active':'') + '"></span>').join('');
  const swipe = s.order < spec.slides.length ?
    '<span class="sep"></span><span class="swipe">' + esc(spec.common.swipe) + '<svg width="30" height="24" viewBox="0 0 30 24" fill="none" aria-hidden="true"><path d="M27 12 H4 M13 3 L4 12 L13 21" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span>' : '';
  const cta = s.cta ? '<section class="cta"><h2>' + esc(s.cta) + '</h2><div class="choices">' +
    [s.labels.sales,s.labels.profit,s.labels.liquidity].map(x => '<div class="choice">' + esc(x) + '</div>').join('') + '</div></section>' : '';
  return '<!DOCTYPE html>\n<html lang="fa" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=1080, initial-scale=1"><title>' +
    esc(spec.title + ' — ' + fa(s.order)) + '</title><style>' + css() + '</style></head><body>' +
    '<main class="slide ' + s.theme + (s.order===1?' cover':'') + '">' +
    '<header class="header"><div class="series">' + esc(spec.common.series) + '</div><div class="counter" aria-label="صفحه ' + fa(s.order) + ' از ' + fa(spec.slides.length) + '"><span>' + fa(s.order) + '</span><span>از</span><span>' + fa(spec.slides.length) + '</span></div></header>' +
    '<section class="heading"><h1>' + title + '</h1>' + body + '</section>' +
    '<div class="diagram" style="top:' + tops[s.order-1] + 'px">' + diagram + '</div>' +
    cta +
    '<footer class="footer"><div class="dots" aria-label="' + s.order + '/' + spec.slides.length + '">' + dots + '</div><div class="footer-left"><span>' + esc(spec.common.diagramNote) + '</span>' + swipe + '</div></footer>' +
    '</main></body></html>\n';
}

async function main() {
  fs.mkdirSync(OUT,{recursive:true});
  const existing = process.argv.includes('--existing');
  if (!existing) {
    for (const s of spec.slides) fs.writeFileSync(path.join(HERE,s.id+'.html'),buildHtml(s));
  }
  const {chromium} = loadPlaywright();
  const executablePath = process.env.CHROME_PATH || (fs.existsSync('/usr/bin/google-chrome') ? '/usr/bin/google-chrome' : undefined);
  const browser = await chromium.launch({headless:true, executablePath, args:['--no-sandbox','--font-render-hinting=none']});
  const report = {browser:browser.version(), slides:[]};
  try {
    const page = await browser.newPage({viewport:{width:spec.canvas.width,height:spec.canvas.height},deviceScaleFactor:1});
    for (const s of spec.slides) {
      const file = path.join(HERE,s.id+'.html');
      await page.goto(require('url').pathToFileURL(file).href,{waitUntil:'load'});
      await page.evaluate(async () => { await document.fonts.ready; });
      const check = await page.evaluate(() => {
        const issues=[];
        const slide=document.querySelector('.slide');
        const fonts=[...document.fonts].map(f=>({family:f.family,weight:f.weight,status:f.status}));
        const rect=e=>{const r=e.getBoundingClientRect();return {x:+r.x.toFixed(1),y:+r.y.toFixed(1),w:+r.width.toFixed(1),h:+r.height.toFixed(1),right:+r.right.toFixed(1),bottom:+r.bottom.toFixed(1)}};
        const texts=[];
        for(const e of slide.querySelectorAll('h1 .line,.body .line,.series,.counter,.footer-left,.cta h2,.choice,svg text')){
          const r=rect(e);
          texts.push({text:e.textContent, ...r});
          if(r.x<48 || r.y<40 || r.right>1032 || r.bottom>1310) issues.push('Text outside safe area: '+e.textContent);
          if(e.scrollWidth>e.clientWidth+2 && !(e instanceof SVGElement)) issues.push('Text overflow: '+e.textContent);
        }
        const sections=[...slide.children].map(e=>({name:e.tagName.toLowerCase()+'.'+e.className,...rect(e)}));
        for(let i=0;i<sections.length;i++)for(let j=i+1;j<sections.length;j++){
          const a=sections[i],b=sections[j];
          if(Math.min(a.right,b.right)-Math.max(a.x,b.x)>1 && Math.min(a.bottom,b.bottom)-Math.max(a.y,b.y)>1)
            issues.push('Section overlap: '+a.name+' / '+b.name);
        }
        const svg=slide.querySelector('.diagram svg');
        const sr=svg.getBoundingClientRect();
        for(const e of svg.querySelectorAll('text')){
          const r=e.getBoundingClientRect();
          if(r.left<sr.left || r.right>sr.right || r.top<sr.top || r.bottom>sr.bottom) issues.push('SVG text outside diagram: '+e.textContent);
        }
        return {fonts,issues,sections,texts,direction:getComputedStyle(slide).direction};
      });
      await page.locator('.slide').screenshot({path:path.join(OUT,s.id+'.png'),type:'png'});
      // Export a standalone SVG copy of each illustration with embedded fonts.
      const standalone = await page.evaluate(() => {
        const svg=document.querySelector('.diagram svg').cloneNode(true);
        const style=document.createElementNS('http://www.w3.org/2000/svg','style');
        style.textContent=[...document.querySelectorAll('style')].map(x=>x.textContent).join('\n').match(/@font-face\s*\{[^}]+\}/g).join('\n');
        svg.insertBefore(style,svg.firstChild);
        return new XMLSerializer().serializeToString(svg);
      });
      fs.writeFileSync(path.join(HERE,s.id+'-diagram.svg'),standalone+'\n');
      report.slides.push({id:s.id,...check});
    }
    fs.copyFileSync(path.join(OUT,spec.cover.sameAs),path.join(OUT,spec.cover.file));
  } finally {
    await browser.close();
  }
  fs.writeFileSync(path.join(HERE,'render-check.json'),JSON.stringify(report,null,2)+'\n');
  console.log(JSON.stringify({browser:report.browser,slides:report.slides.map(s=>({id:s.id,fonts:s.fonts.map(f=>f.weight+':'+f.status),issues:s.issues,sections:s.sections}))},null,2));
}
main().catch(e=>{console.error(e);process.exit(1)});
