/* أنلماد تيس — منطق الموقع */
(function () {
  'use strict';
  const D = window.DATA || {};
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
  const toast = (m) => {
    const t = $('#toast');
    if (!t) return;
    t.textContent = m; t.classList.add('on');
    clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove('on'), 1800);
  };

  /* ---------------- i18n ---------------- */
  const T = window.I18N || {};
  const MONTHS = {
    fr: ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'],
    ar: ['يناير', 'فبراير', 'مارس', 'أبريل', 'ماي', 'يونيو', 'يوليوز', 'غشت', 'شتنبر', 'أكتوبر', 'نونبر', 'دجنبر']
  };
  let lang = localStorage.getItem('aslmd-lang') || 'ar';

  function translateAll() {
    $$('[data-i18n]').forEach((el) => {
      if (!el._ar) el._ar = el.textContent;
      const key = el._ar.trim();
      el.textContent = (lang !== 'ar' && T[key] && T[key][lang]) ? T[key][lang] : el._ar;
    });
    $$('[data-date]').forEach((el) => {
      const d = new Date(el.dataset.date + 'T12:00:00');
      if (isNaN(d)) return;
      if (!el._iso) el._iso = el.dataset.date;
      if (lang === 'fr') el.textContent = d.getDate() + ' ' + MONTHS.fr[d.getMonth()] + ' ' + d.getFullYear();
      else if (lang === 'ar') el.textContent = d.getDate() + ' ' + MONTHS.ar[d.getMonth()] + ' ' + d.getFullYear();
      else el.textContent = d.getDate() + '.' + (d.getMonth() + 1) + '.' + d.getFullYear();
    });
    document.documentElement.lang = lang === 'ar' ? 'ar' : (lang === 'fr' ? 'fr' : 'ber');
    document.documentElement.dir = 'rtl';
    $$('.mini[data-fr]').forEach((b) => {
      const sp = b.querySelector('[data-i18n]');
      if (!sp) return;
      if (!sp._ar) sp._ar = sp.textContent;
      sp.textContent = (lang === 'fr') ? b.dataset.fr : sp._ar;
    });
    ['placeholder', 'aria-label', 'title', 'alt', 'value'].forEach((a) => {
      $$('[data-ar-' + a + ']').forEach((el) => {
        const k = el.getAttribute('data-ar-' + a).trim();
        el.setAttribute(a, (lang !== 'ar' && T[k] && T[k][lang]) ? T[k][lang] : el.getAttribute('data-ar-' + a));
      });
    });
    $$('.lang button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.lang === lang)));
  }
  $$('.lang button').forEach((b) => b.onclick = () => {
    lang = b.dataset.lang; localStorage.setItem('aslmd-lang', lang); translateAll();
  });
  translateAll();

  /* ---------------- search ---------------- */
  const qEl = $('#q');
  // كل تسميات المواضيع: يُبحث بالإنجليزية والعربية والفرنسية
  const THEMES = {
    ecole: { ar: 'المدرسة', fr: 'école' },
    famille: { ar: 'العائلة', fr: 'famille' },
    maison: { ar: 'المنزل', fr: 'maison' },
    quartier: { ar: 'الحي', fr: 'quartier' },
    nature: { ar: 'عناصر الطبيعة', fr: 'nature' },
    animaux: { ar: 'الحيوانات', fr: 'animaux' },
    corps: { ar: 'الجسم', fr: 'corps' },
    nourriture: { ar: 'الطعام', fr: 'nourriture' },
    adjectifs: { ar: 'الصفات', fr: 'adjectifs' },
    verbes: { ar: 'الأفعال', fr: 'verbes' },
    identite: { ar: 'الهوية', fr: 'identité' }
  };
  // البحث لا يفرّق بين الهمزات ولا التشكيل ولا الحركات الفرنسية
  const norm = (s) => (s == null ? '' : String(s)).toLowerCase()
    .replace(/[\u064B-\u0652\u0670\u0640]/g, '')
    .replace(/[\u0623\u0625\u0622\u0671]/g, '\u0627')
    .replace(/\u0649/g, '\u064A')
    .replace(/\u0626/g, '\u064A')
    .replace(/\u0624/g, '\u0648')
    .replace(/\u0629/g, '\u0647')
    .normalize('NFD').replace(/[\u0300-\u036f]/g, '')
    .trim();
  const themeOf = (k) => THEMES[k] || { ar: '', fr: '' };
  function wPic(w) {
    const im = w.im || [];
    if (im[0] === 'img') return `<img src="img/${im[1]}" alt="" loading="lazy">`;
    if (im[0] === 'svg' && window.SVGS && window.SVGS[im[1]]) return window.SVGS[im[1]];
    return '';
  }
  function search(term) {
    const qn = norm(term);
    const box = $('#results');
    if (!box) return;
    if (!qn) { box.innerHTML = ''; return; }
    const hit = (s) => norm(s).includes(qn);
    const any = (...parts) => parts.some((p) => Array.isArray(p) ? p.some(hit) : hit(p));
    // كل حقل في الكلمة قابل للبحث: تيفيناغ، لاتيني، عربية، فرنسية، الموضوع (بثلاث لغات)، اسم الصورة أو الرسم
    const words = (D.words || []).map((w, i) => ({ w, i })).filter(({ w }) => {
      const th = themeOf(w.th);
      const im = w.im || [];
      return any(w.t, w.l, w.ar, w.fr, w.th, th.ar, th.fr, im[1]);
    });
    const sentences = (D.sentences || []).filter((s) => {
      const im = s.im || [];
      return any(s.t, s.l, s.ar, s.fr, im[1]);
    });
    const letters = (D.letters || []).map((l, i) => ({ l, i })).filter(({ l }) =>
      any(l.c, l.name, l.iso, l.ipa, l.ar, l.note, l.ex && l.ex.t, l.ex && l.ex.l, l.ex && l.ex.ar, l.ex && l.ex.fr));
    const lessons = (D.lessons || []).map((l, i) => ({ l, i })).filter(({ l }) =>
      any(l.title, l.obj, l.axis, l.axisTif, l.lv, l.words && l.words.map((x) => x.t || x)));
    const stories = (D.stories || []).map((s, i) => ({ s, i })).filter(({ s }) =>
      any(s.title, s.t, s.body, s.moral, s.fr_body, s.words && s.words.map((x) => [x.t, x.ar, x.fr])));
    const posts = (D.posts || []).filter((p) => any(p.title, p.tag, p.date, p.body));
    let out = '';
    const group = (title, n, items) => n ? `<div class="result-group"><h2>${title} (${n})</h2><div class="items">${items}</div></div>` : '';
    out += group('الكلمات', words.length, words.slice(0, 24).map(({ w, i }) => {
      const th = themeOf(w.th);
      return `<a class="item" href="word-${String(i + 1).padStart(3, '0')}.html">
        <div class="pic">${wPic(w)}</div>
        <div><div class="t tif">${w.t}</div><div class="lat">${w.l}</div><div class="ar">${w.ar}</div><div class="fr">${w.fr}</div>
        <div class="meta">${th.ar}</div></div></a>`;
    }).join('')
      + (words.length > 24 ? `<p class="meta">و${words.length - 24} نتيجة أخرى. <a href="words.html">افتح صفحة الكلمات لتصفية أدق</a>.</p>` : ''));
    out += group('الجمل', sentences.length, sentences.map((s) => `<a class="item" href="sentences.html">
        <div class="pic">${wPic(s)}</div>
        <div><div class="t tif">${s.t}</div><div class="ar">${s.ar}</div><div class="fr">${s.fr}</div></div></a>`).join(''));
    out += group('الحروف', letters.length, letters.map(({ l, i }) => `<a class="item" href="letter-${String(i + 1).padStart(2, '0')}.html">
        <div><div class="t tif">${l.c}</div><div class="ar">${l.name} — ${l.ar || ''}</div><div class="meta">${l.iso || ''} ${l.ipa || ''}</div></div></a>`).join(''));
    out += group('الدروس', lessons.length, lessons.map(({ l, i }) => `<a class="item" href="lesson-${String(i + 1).padStart(2, '0')}.html">
        <div><div class="ar" style="font-weight:600">${l.title}</div><div class="fr">المستوى ${l.lv} · ${l.axis}</div></div></a>`).join(''));
    out += group('القصص', stories.length, stories.map(({ s, i }) => `<a class="item" href="story-${String(i + 1).padStart(2, '0')}.html">
        <div><div class="ar" style="font-weight:600">${s.title}</div><div class="fr">${s.moral}</div></div></a>`).join(''));
    out += group('المنشورات', posts.length, posts.map((p) => `<a class="item" href="posts.html#${p.id}"><div><div class="ar" style="font-weight:600">${p.title}</div></div></a>`).join(''));
    box.innerHTML = out || `<p class="lede" data-i18n="لا نتيجة">${lang === 'ar' ? 'لا نتيجة' : (T['لا نتيجة'][lang] || 'لا نتيجة')}</p>`;
  }
  if (qEl) {
    const params = new URLSearchParams(location.search);
    if (params.get('q')) { qEl.value = params.get('q'); search(params.get('q')); }
    qEl.oninput = (e) => {
      search(e.target.value);
      const u = new URL(location.href);
      if (e.target.value) u.searchParams.set('q', e.target.value); else u.searchParams.delete('q');
      history.replaceState(null, '', u);
    };
  }
  const sb = $('#searchBtn');
  if (sb) sb.onclick = () => {
    const onSearch = location.pathname.endsWith('search.html');
    if (onSearch) { qEl && qEl.focus(); } else location.href = 'search.html';
  };

  /* ---------------- letters copy ---------------- */
  $$('.letter').forEach((el) => el.onclick = () => {
    const c = $('.g', el).textContent;
    navigator.clipboard.writeText(c).then(() => toast('نُسخ الحرف ' + c), () => toast('تعذّر النسخ'));
  });

  /* ---------------- audio ---------------- */
  $$('[data-audio]').forEach((b) => b.onclick = () => {
    const a = new Audio(b.dataset.audio);
    a.play().catch(() => toast('تعذّر التشغيل'));
  });
  $$('[data-say]').forEach((b) => b.onclick = () => {
    const t = b.dataset.say;
    getRec(t).then((blob) => {
      if (blob) { new Audio(URL.createObjectURL(blob)).play(); return; }
      openRecorder(t);
    });
  });

  /* recorder (words) */
  let dbp;
  function db() {
    if (dbp) return dbp;
    dbp = new Promise((res, rej) => {
      const r = indexedDB.open('aslmd-audio', 1);
      r.onupgradeneeded = () => r.result.createObjectStore('rec');
      r.onsuccess = () => res(r.result); r.onerror = () => rej(r.error);
    });
    return dbp;
  }
  function getRec(k) { return db().then((d) => new Promise((res) => { const t = d.transaction('rec', 'readonly'); const q = t.objectStore('rec').get(k); q.onsuccess = () => res(q.result || null); q.onerror = () => res(null); })).catch(() => null); }
  function putRec(k, b) { return db().then((d) => new Promise((res) => { const t = d.transaction('rec', 'readwrite'); t.objectStore('rec').put(b, k); t.oncomplete = res; })); }
  let rec = null, chunks = [], stream = null;
  function openRecorder(word) {
    if (!navigator.mediaDevices) { toast('التسجيل غير مدعوم في هذا المتصفح'); return; }
    navigator.mediaDevices.getUserMedia({ audio: true }).then((s) => {
      stream = s; chunks = [];
      rec = new MediaRecorder(s, MediaRecorder.isTypeSupported('audio/webm') ? { mimeType: 'audio/webm' } : undefined);
      rec.ondataavailable = (e) => { if (e.data.size) chunks.push(e.data); };
      rec.onstop = () => {
        putRec(word, new Blob(chunks, { type: chunks[0] ? chunks[0].type : 'audio/webm' })).then(() => {
          stream.getTracks().forEach((t) => t.stop());
          toast('حُفظ نطق «' + word + '» في هذا المتصفح');
        });
      };
      rec.start();
      toast('يُسجّل الآن… اضغط مرة أخرى للإيقاف');
      const stop = () => { if (rec && rec.state === 'recording') rec.stop(); document.removeEventListener('click', stop); };
      setTimeout(() => document.addEventListener('click', stop, { once: true }), 300);
    }).catch(() => toast('لم يُسمح باستخدام المِيكروفون'));
  }

  /* ---------------- timetable (editable, saved) ---------------- */
  const TT_KEY = 'aslmd-tt-v3';
  const TT_DAYS = 7;
  const TT_DEF = {
    model: 'classic',
    head: { king: 'المملكة المغربية', min: 'وزارة التربية الوطنية والتعليم الأولي والرياضة',
            acad: 'الأكاديمية الجهوية للتربية والتكوين', dir: '…………', dirTif: '…………',
            name: '…………………', school: '…………………', school2: '…………………', year: '2026/2027' },
    rows: [
      { t: 'p', time: '08:00 — 10:00', label: 'الحصة الأولى', sec: 1, cells: [] },
      { t: 'p', time: '10:00 — 12:00', label: 'الحصة الثانية', sec: 2, cells: [] },
      { t: 'b', time: '12:00 — 14:00', label: 'استراحة الغذاء' },
      { t: 'p', time: '14:00 — 16:30', label: 'الحصة الثالثة', sec: 3, cells: [] }
    ]
  };
  const ttSheet = $('#ttSheet');
  if (ttSheet) {
    const ttBody = $('#ttBody');
    const clone = (o) => JSON.parse(JSON.stringify(o));
    let M = (function () {
      try { const s = JSON.parse(localStorage.getItem(TT_KEY) || 'null'); if (s && s.rows && s.rows.length) return s; } catch (e) {}
      return clone(TT_DEF);
    })();
    const saveTT = () => localStorage.setItem(TT_KEY, JSON.stringify(M));
    const headId = (k) => '#tt' + k.charAt(0).toUpperCase() + k.slice(1);
    const esc = (s) => String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    const optsHTML = (cur) => {
      const tpl = $('#ttOpts');
      let h = tpl ? tpl.innerHTML : '';
      if (cur) h = h.replace('value="' + cur + '"', 'value="' + cur + '" selected');
      return h;
    };
    const slotHTML = (ri, ci, si, sl) => (
      '<div class="slot" data-s="' + (sl.s || '') + '">' +
      '<select class="subj" data-r="' + ri + '" data-c="' + ci + '" data-i="' + si + '" aria-label="المادة">' + optsHTML(sl.s || '') + '</select>' +
      '<span class="stxt" contenteditable="true" data-r="' + ri + '" data-c="' + ci + '" data-i="' + si + '" data-ph="1APG · المستوى · 11h30+ q4">' + esc(sl.txt || '') + '</span>' +
      '<button class="del-slot no-print" data-rs="' + ri + '" data-cs="' + ci + '" data-is="' + si + '" aria-label="حذف الحصة">−</button>' +
      '</div>');
    function render() {
      ttSheet.dataset.model = M.model;
      $$('.model-btn').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.model === M.model)));
      Object.keys(M.head).forEach((k) => { const el = $(headId(k)); if (el) el.textContent = M.head[k]; });
      ttBody.innerHTML = M.rows.map((r, ri) => {
        if (r.t === 'b') {
          return '<tr class="brk" data-i="' + ri + '"><th scope="row">' +
            '<span contenteditable="true" data-k="time">' + esc(r.time || '') + '</span>' +
            '<button class="del no-print" data-del="' + ri + '" aria-label="حذف الصف">×</button></th>' +
            '<td colspan="' + TT_DAYS + '"><span contenteditable="true" data-k="label">' + esc(r.label) + '</span></td></tr>';
        }
        const cells = [];
        for (let ci = 0; ci < TT_DAYS; ci++) {
          const slots = (r.cells && r.cells[ci]) || [];
          let inner = slots.map((sl, si) => slotHTML(ri, ci, si, sl)).join('');
          if (slots.length < 2) inner += '<button class="add-slot no-print" data-ra="' + ri + '" data-ca="' + ci + '" aria-label="إضافة حصة">+</button>';
          cells.push('<td data-r="' + ri + '" data-c="' + ci + '">' + inner + '</td>');
        }
        return '<tr data-i="' + ri + '" data-sec="' + (r.sec || (ri % 4) + 1) + '"><th scope="row">' +
          '<span contenteditable="true" data-k="time">' + esc(r.time) + '</span>' +
          '<small contenteditable="true" data-k="label">' + esc(r.label) + '</small>' +
          '<button class="del no-print" data-del="' + ri + '" aria-label="حذف الصف">×</button></th>' + cells.join('') + '</tr>';
      }).join('');
      bindRows();
    }
    function cellOf(ri, ci) {
      M.rows[ri].cells = M.rows[ri].cells || [];
      M.rows[ri].cells[ci] = M.rows[ri].cells[ci] || [];
      return M.rows[ri].cells[ci];
    }
    function bindRows() {
      $$('[data-k]', ttBody).forEach((el) => {
        el.addEventListener('input', () => {
          const i = +el.closest('tr').dataset.i;
          M.rows[i][el.dataset.k] = el.textContent.trim(); saveTT();
        });
      });
      $$('select.subj', ttBody).forEach((sel) => {
        sel.onchange = () => {
          const arr = cellOf(+sel.dataset.r, +sel.dataset.c);
          arr[+sel.dataset.i] = Object.assign({}, arr[+sel.dataset.i], { s: sel.value });
          sel.closest('.slot').dataset.s = sel.value;
          saveTT();
        };
      });
      $$('.stxt', ttBody).forEach((sp) => {
        sp.addEventListener('input', () => {
          const arr = cellOf(+sp.dataset.r, +sp.dataset.c);
          arr[+sp.dataset.i] = Object.assign({}, arr[+sp.dataset.i], { txt: sp.textContent.trim() });
          saveTT();
        });
      });
      $$('[data-del]', ttBody).forEach((b) => {
        b.onclick = () => { M.rows.splice(+b.dataset.del, 1); saveTT(); render(); };
      });
      $$('.add-slot', ttBody).forEach((b) => {
        b.onclick = () => { cellOf(+b.dataset.ra, +b.dataset.ca).push({ s: '', txt: '' }); saveTT(); render(); };
      });
      $$('.del-slot', ttBody).forEach((b) => {
        b.onclick = () => { cellOf(+b.dataset.rs, +b.dataset.cs).splice(+b.dataset.is, 1); saveTT(); render(); };
      });
    }
    Object.keys(TT_DEF.head).forEach((k) => {
      const el = $(headId(k));
      if (el) el.addEventListener('input', () => { M.head[k] = el.textContent.trim(); saveTT(); });
    });
    $$('.model-btn').forEach((b) => {
      b.onclick = () => { M.model = b.dataset.model; saveTT(); render(); };
    });
    if ($('#ttAddPeriod')) $('#ttAddPeriod').onclick = () => {
      const n = M.rows.filter((r) => r.t === 'p').length + 1;
      M.rows.push({ t: 'p', time: '—', label: 'الحصة ' + n, sec: ((n - 1) % 4) + 1, cells: [] });
      saveTT(); render();
    };
    if ($('#ttAddBreak')) $('#ttAddBreak').onclick = () => {
      M.rows.push({ t: 'b', time: '', label: 'استراحة' }); saveTT(); render();
    };
    if ($('#ttPrint')) $('#ttPrint').onclick = () => window.print();
    if ($('#ttPdf')) $('#ttPdf').onclick = () => { toast('اختر «حفظ بصيغة PDF» في نافذة الطباعة'); setTimeout(() => window.print(), 400); };
    if ($('#ttPng')) $('#ttPng').onclick = () => exportTableImage('image/png', 'png');
    if ($('#ttJpg')) $('#ttJpg').onclick = () => exportTableImage('image/jpeg', 'jpg');
    if ($('#ttClear')) $('#ttClear').onclick = () => {
      if (!confirm('تصفير الجدول والبيانات؟')) return;
      M = clone(TT_DEF); saveTT(); render();
    };
    render();
  }

  function exportTableImage(mime, ext) {
    const table = $('#ttTable');
    if (!table) return;
    const trs = $$('tbody tr', table);
    const cols = 8;
    const cw = 132, rh = 118, brh = 26, pad = 30, headh = 96;
    let H = pad * 2 + headh;
    trs.forEach((tr) => { H += tr.classList.contains('brk') ? brh : rh; });
    H += 90;
    const W = pad * 2 + cw * cols;
    const c = document.createElement('canvas');
    const s = 2; c.width = W * s; c.height = H * s;
    const x = c.getContext('2d'); x.scale(s, s);
    x.fillStyle = '#fff'; x.fillRect(0, 0, W, H);
    const F = '"Cairo", "Noto Naskh Arabic", sans-serif';
    const FT = '"Tifinagh", "Cairo", sans-serif';
    const txt = (id, dflt) => { const el = $('#' + id); return el ? el.textContent.trim() : dflt; };
    x.fillStyle = '#111'; x.textBaseline = 'alphabetic';
    x.textAlign = 'right'; x.font = '700 13px ' + F;
    x.fillText(txt('ttKing', ''), W - pad, pad + 14);
    x.font = '400 10.5px ' + F; x.fillStyle = '#333';
    x.fillText(txt('ttMin', ''), W - pad, pad + 30);
    x.fillText(txt('ttAcad', ''), W - pad, pad + 46);
    x.textAlign = 'left'; x.font = '400 11px ' + FT;
    x.fillText('ⵜⴰⴳⵍⴷⵉⵜ ⵏ ⵍⵎⵖⵔⵉⴱ', pad, pad + 14);
    x.fillText('ⵜⴰⵎⴰⵡⴰⵙⵜ ⵏ ⵓⵙⵍⵎⴷ ⴰⵏⴰⵎⵓⵔ', pad, pad + 30);
    x.fillText('ⵜⴰⵙⴷⴰⵡⵉⵜ ⵜⴰⵏⴰⵎⵓⵔⵜ ⵏ ⵓⵙⵍⵎⴷ', pad, pad + 46);
    x.textAlign = 'center'; x.fillStyle = '#111'; x.font = '700 14px ' + F;
    x.fillText('ⵣ', W / 2, pad + 30);
    x.strokeStyle = '#111'; x.lineWidth = 1.4;
    x.beginPath(); x.moveTo(pad, pad + 56); x.lineTo(W - pad, pad + 56); x.stroke();
    x.textAlign = 'right'; x.font = '400 11px ' + F; x.fillStyle = '#222';
    x.fillText('المديرية الإقليمية ب' + txt('ttDir', ''), W - pad, pad + 72);
    x.textAlign = 'left'; x.font = '400 11px ' + FT;
    x.fillText('ⵜⴰⵎⵀⵍⴰ ⵜⴰⵙⴳⴰⵡⵜ ⴳ ' + txt('ttDirTif', ''), pad, pad + 72);
    x.textAlign = 'center'; x.fillStyle = '#111'; x.font = '700 12.5px ' + F;
    x.fillText('استعمال الزمن — ⵓⵙⵎⵓⵜⵜⵉ ⵏ ⵡⴰⴽⵓⴷ', W / 2, pad + 88);
    let y = pad + headh;
    const head = ['التوقيت', 'الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد'];
    head.forEach((h, i) => {
      const cx = pad + i * cw;
      x.fillStyle = '#f1f3f5'; x.fillRect(cx, y, cw, 26); x.strokeStyle = '#111'; x.lineWidth = 1.1; x.strokeRect(cx, y, cw, 26);
      x.fillStyle = '#111'; x.font = '700 10.5px ' + F; x.textAlign = 'center'; x.textBaseline = 'middle';
      x.fillText(h, cx + cw / 2, y + 13);
    });
    y += 26;
    const COL = { a: '#dbe7ff', b: '#d8f0e2', c: '#fff0d0', d: '#e9ddff', e: '#ffdada', f: '#d6f2f5', g: '#f3ecdc', h: '#e6ebf0' };
    trs.forEach((tr) => {
      if (tr.classList.contains('brk')) {
        const td = ($('td', tr) || {}).textContent || '';
        x.fillStyle = '#f1f3f5'; x.fillRect(pad, y, cw, brh); x.strokeRect(pad, y, cw, brh);
        x.fillStyle = '#f7f8f9'; x.fillRect(pad + cw, y, cw * (cols - 1), brh); x.strokeRect(pad + cw, y, cw * (cols - 1), brh);
        x.fillStyle = '#555'; x.font = '400 10.5px ' + F; x.textAlign = 'center';
        x.fillText(td.trim(), pad + cw + (cw * (cols - 1)) / 2, y + brh / 2);
        y += brh; return;
      }
      const th = $('th', tr);
      const t0 = ($('span', th) || {}).textContent || '';
      x.fillStyle = '#fafafa'; x.fillRect(pad, y, cw, rh); x.strokeRect(pad, y, cw, rh);
      x.fillStyle = '#111'; x.font = '600 10px ' + F; x.textAlign = 'center'; x.textBaseline = 'middle';
      x.fillText(t0.trim(), pad + cw / 2, y + rh / 2);
      $$('td', tr).forEach((td, ci) => {
        const cx = pad + (ci + 1) * cw;
        x.strokeStyle = '#111'; x.lineWidth = 1.1; x.strokeRect(cx, y, cw, rh);
        const slots = $$('.slot', td);
        const hh = slots.length ? rh / slots.length : rh;
        slots.forEach((sl, si) => {
          const sub = sl.dataset.s;
          if (sub && COL[sub]) { x.fillStyle = COL[sub]; x.fillRect(cx, y + si * hh, cw, hh); x.strokeRect(cx, y + si * hh, cw, hh); }
          const body = (sl.querySelector('.stxt') || {}).textContent || '';
          x.fillStyle = '#111'; x.font = '600 9px ' + F; x.textAlign = 'center';
          const lines = body.split('·').map((z) => z.trim()).filter(Boolean);
          lines.forEach((ln, li) => x.fillText(ln.slice(0, 20), cx + cw / 2, y + si * hh + hh / 2 + (li - (lines.length - 1) / 2) * 12));
        });
      });
      y += rh;
    });
    x.fillStyle = '#333'; x.font = '600 11px ' + F; x.textAlign = 'center';
    ['الأستاذ(ة)', 'المدير(ة)', 'المفتش(ة)'].forEach((t, i) => {
      x.fillText(t, pad + cw + (cw * 7) * (i + 1) / 4, y + 24);
    });
    x.fillStyle = '#666'; x.font = '10px ' + F;
    x.fillText('تصميم وتطوير الأستاذ سفيان زعيم', W / 2, y + 62);
    const a = document.createElement('a');
    a.download = 'استعمال-الزمن.' + ext;
    a.href = c.toDataURL(mime, 0.92);
    a.click();
    toast('نُزّلت الصورة');
  }

  /* ---------------- ID card ---------------- */
  const cf = $('#cardForm');
  if (cf) {
    const f = (n) => (cf.elements[n] ? cf.elements[n].value : '');
    const render = () => {
      const pv = $('#cardPreview');
      if (!pv) return;
      pv.innerHTML = `<div class="idcard" id="idCard">
        <div class="ph">ⵣ</div>
        <div class="lines">
          <div><b>الاسم</b><span>${f('name_ar')}</span></div>
          <div><b class="tif">ⵜⵉⴼⵉⵏⴰⵖ</b><span class="tif" style="font-size:19px;color:var(--accent)">${f('name_tif')}</span></div>
          <div><b>Français</b><span>${f('name_fr')}</span></div>
          <div><b>المؤسسة</b><span>${f('school')}</span></div>
          <div><b>المادة / المستوى</b><span>${f('subject')} — ${f('level')}</span></div>
          <div><b>السنة الدراسية</b><span>${f('year')}</span></div>
        </div>
        <div style="grid-column:1/-1;border-top:1px solid #2a3b5a;padding-top:10px;font-size:11.5px;color:var(--muted)">
          تصميم وتطوير الأستاذ سفيان زعيم</div>
      </div>`;
    };
    cf.addEventListener('input', render);
    render();
    $('#cardPrint').onclick = () => window.print();
    $('#cardPng').onclick = () => {
      const W = 900, H = 420, c = document.createElement('canvas');
      const s = 2; c.width = W * s; c.height = H * s;
      const x = c.getContext('2d'); x.scale(s, s);
      const g = x.createLinearGradient(0, 0, W, H);
      g.addColorStop(0, '#12303a'); g.addColorStop(1, '#0e2230');
      x.fillStyle = g; x.fillRect(0, 0, W, H);
      x.strokeStyle = '#2ec4b6'; x.lineWidth = 3; x.strokeRect(10, 10, W - 20, H - 20);
      x.fillStyle = '#2ec4b6'; x.font = '64px Tifinagh, sans-serif'; x.textAlign = 'center'; x.fillText('ⵣ', W - 90, 105);
      x.textAlign = 'right'; x.fillStyle = '#e9eefb';
      const rows = [['الاسم', f('name_ar')], ['ⵜⵉⴼⵉⵏⴰⵖ', f('name_tif')], ['Français', f('name_fr')],
                    ['المؤسسة', f('school')], ['المادة', f('subject')], ['المستوى', f('level')], ['السنة الدراسية', f('year')]];
      let y = 90;
      rows.forEach((r) => {
        x.fillStyle = '#93a1bd'; x.font = '600 15px "Noto Naskh Arabic", sans-serif'; x.fillText(r[0], W - 40, y);
        x.fillStyle = '#e9eefb'; x.font = '19px "Noto Naskh Arabic", sans-serif'; x.fillText(r[1] || '—', W - 190, y);
        x.strokeStyle = '#2a3b5a'; x.beginPath(); x.moveTo(40, y + 14); x.lineTo(W - 40, y + 14); x.stroke();
        y += 42;
      });
      x.fillStyle = '#93a1bd'; x.font = '12px sans-serif'; x.textAlign = 'center';
      x.fillText('تصميم وتطوير الأستاذ سفيان زعيم', W / 2, H - 24);
      const a = document.createElement('a'); a.download = 'carte-enseignant.png'; a.href = c.toDataURL('image/png'); a.click();
      toast('نُزّلت البطاقة');
    };
  }


  /* ---------------- lesson quiz (inline) ---------------- */
  function bindQuiz() {
    $$('[data-quiz]').forEach((box) => {
      if (box.dataset.bound) return;
      box.dataset.bound = '1';
      const btns = $$('.mini', box);
      btns.forEach((b) => b.onclick = () => {
        if (box.dataset.done) return;
        box.dataset.done = '1';
        const ok = b.dataset.ok === 'True' || b.dataset.ok === 'true';
        b.classList.add(ok ? 'ok' : 'bad');
        let right = null;
        btns.forEach((x) => {
          if (x.dataset.ok === 'True' || x.dataset.ok === 'true') { x.classList.add('ok'); right = x; }
          x.disabled = true;
        });
        const line = document.createElement('p');
        line.className = 'qres ' + (ok ? 'good' : 'bad');
        line.textContent = ok ? 'إجابة صحيحة ✓' : 'إجابة خاطئة — الصحيح: ' + (right ? right.textContent : '');
        box.insertAdjacentElement('afterend', line);
      });
    });
  }
  bindQuiz();

  /* ---------------- games ---------------- */
  const ga = $('#gameArea');
  const bestOf = (k) => +(localStorage.getItem('aslmd-best-' + k) || 0);
  const showBest = () => $$('[data-game]').forEach((b) => {
    const k = b.dataset.game, v = bestOf(k);
    let tag = b.querySelector('.best');
    if (!tag) { tag = document.createElement('p'); tag.className = 'best'; b.appendChild(tag); }
    tag.textContent = v ? 'أفضل نتيجة: ' + v + ' من 6' : 'لم تُلعب بعد';
  });
  $$('[data-game]').forEach((b) => b.onclick = () => startGame(b.dataset.game, ga));
  showBest();
  if (ga && !ga.innerHTML.trim()) startGame('letter', ga);
  function pick(arr, n) { const c = arr.slice(), o = []; while (o.length < n && c.length) o.push(c.splice(Math.floor(Math.random() * c.length), 1)[0]); return o; }
  function startGame(kind, host) {
    if (!host) return;
    let score = 0, qn = 0; const total = 6;
    const next = () => {
      if (qn >= total) {
        const prev = bestOf(kind);
        if (score > prev) { localStorage.setItem('aslmd-best-' + kind, String(score)); showBest(); }
        const best = Math.max(prev, score);
        host.innerHTML = `<div class="card"><h3>النتيجة: ${score} من ${total}</h3>
          <p class="meta">أفضل نتيجة لك: ${best} من ${total}</p>
          <button class="btn primary" id="again">العب مرة أخرى</button></div>`;
        $('#again').onclick = () => startGame(kind, host);
        return;
      }
      qn++;
      let prompt = '', correct = '', opts = [];
      if (kind === 'letter') {
        const l = pick(D.letters, 1)[0];
        prompt = `<div style="font-family:Tifinagh;font-size:64px;color:var(--accent);text-align:center">${l.c}</div>`;
        correct = l.name;
        opts = [correct].concat(pick(D.letters.filter((x) => x.name !== l.name), 3).map((x) => x.name));
      } else if (kind === 'word') {
        const w = pick(D.words, 1)[0];
        prompt = `<div style="text-align:center"><img src="img/${w.im[1]}" style="width:120px;height:120px;object-fit:cover;border-radius:12px" alt=""></div>`;
        correct = w.t;
        opts = [correct].concat(pick(D.words.filter((x) => x.t !== w.t), 3).map((x) => x.t));
      } else {
        const n = pick(D.numbers, 1)[0];
        prompt = `<div style="font-family:Tifinagh;font-size:44px;color:var(--accent);text-align:center">${n.t}</div>`;
        correct = String(n.v);
        opts = [correct].concat(pick(D.numbers.filter((x) => x.v !== n.v), 3).map((x) => String(x.v)));
      }
      opts = pick(opts, opts.length);
      host.innerHTML = `<div class="card"><div class="meta qbar">سؤال ${qn} من ${total} · النتيجة ${score}</div>${prompt}
        <div class="row" style="margin-top:12px">${opts.map((o) => `<button class="mini" data-o="${o}" style="flex:1;padding:12px">${o}</button>`).join('')}</div></div>`;
      $$('.mini', host).forEach((b) => b.onclick = () => {
        if (host.dataset.locked) return;
        host.dataset.locked = '1';
        const ok = b.dataset.o === correct;
        if (ok) score++;
        b.classList.add(ok ? 'ok' : 'bad');
        $$('.mini', host).forEach((x) => {
          if (x.dataset.o === correct) x.classList.add('ok');
          x.disabled = true;
        });
        const line = document.createElement('p');
        line.className = 'qres ' + (ok ? 'good' : 'bad');
        line.textContent = ok ? 'إجابة صحيحة ✓' : 'إجابة خاطئة — الصحيح: ' + correct;
        host.querySelector('.card').appendChild(line);
        const bar = host.querySelector('.qbar');
        if (bar) bar.textContent = 'سؤال ' + qn + ' من ' + total + ' · النتيجة ' + score;
        setTimeout(() => { host.dataset.locked = ''; next(); }, 950);
      });
    };
    next();
  }
})();

/* ---- v2: theme toggle (dark by default, remembered) ---- */
(function () {
  var KEY = 'anlmad-theme';
  var root = document.documentElement;
  try {
    var saved = localStorage.getItem(KEY);
    if (saved === 'light' || saved === 'dark') root.setAttribute('data-theme', saved);
  } catch (e) {}
  function current() { return root.getAttribute('data-theme') === 'light' ? 'light' : 'dark'; }
  function apply(t) {
    root.setAttribute('data-theme', t);
    try { localStorage.setItem(KEY, t); } catch (e) {}
    var b = document.getElementById('theme-toggle');
    if (b) {
      b.setAttribute('aria-label', t === 'light' ? 'الوضع الليلي' : 'الوضع النهاري');
      b.setAttribute('title', t === 'light' ? 'الوضع الليلي' : 'الوضع النهاري');
      b.innerHTML = t === 'light'
        ? '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg>'
        : '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.6v2.2M12 19.2v2.2M2.6 12h2.2M19.2 12h2.2M5.2 5.2l1.6 1.6M17.2 17.2l1.6 1.6M18.8 5.2l-1.6 1.6M6.8 17.2l-1.6 1.6"/></svg>';
    }
  }
  function mount() {
    var tools = document.querySelector('header.site .tools');
    if (!tools || document.getElementById('theme-toggle')) return;
    var b = document.createElement('button');
    b.id = 'theme-toggle';
    b.className = 'icon-btn';
    b.type = 'button';
    b.addEventListener('click', function () { apply(current() === 'light' ? 'dark' : 'light'); });
    tools.insertBefore(b, tools.firstChild);
    apply(current());
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mount);
  else mount();
})();
