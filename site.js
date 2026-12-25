/* أسلمد تيس — منطق الموقع */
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
  const T = {
    'الرئيسية': { fr: 'Accueil', tif: 'ⴰⵙⵏⵓⴱⴳ' },
    'الدروس': { fr: 'Leçons', tif: 'ⵜⵉⵎⵙⵉⵔⵉⵏ' },
    'استعمال الزمن': { fr: 'Emploi du temps', tif: 'ⴰⵙⵎⵓⵜⵜⴳ ⵏ ⵡⴰⴽⵓⴷ' },
    'ملفات تربوية': { fr: 'Documents', tif: 'ⵉⴼⵓⵢⵍⴰ' },
    'البطاقة الشخصية': { fr: 'Carte professionnelle', tif: 'ⵜⴰⴽⴰⵕⴹⴰ ⵜⵓⵎⴰⵏⵜ' },
    'المنشورات': { fr: 'Actualités', tif: 'ⵉⵎⵢⴰⵡⴰⴷⵏ' },
    'أنشطة التلميذ': { fr: 'Activités de l’élève', tif: 'ⵜⵉⵎⵀⴰⵍ ⵏ ⵓⵏⵍⵎⴰⴷ' },
    'المعجم': { fr: 'Lexique', tif: 'ⴰⵎⴰⵡⴰⵍ' },
    'عن الموقع': { fr: 'À propos', tif: 'ⵖⴼ ⵓⵙⵉⵜ' },
    'بحث': { fr: 'Recherche', tif: 'ⴰⵙⵉⴳⵣⵉ' },
    'ابحث في الموقع': { fr: 'Rechercher sur le site', tif: 'ⵙⵉⴳⵣⵉ ⴳ ⵓⵙⵉⵜ' },
    'أقسام الموقع': { fr: 'Sections du site', tif: 'ⵜⵉⵙⵎⵉⵔⵉⵏ ⵏ ⵓⵙⵉⵜ' },
    'آخر المنشورات': { fr: 'Dernières actualités', tif: 'ⵉⵎⵢⴰⵡⴰⴷⵏ ⵉⵎⴳⴳⵓⵔⴰ' },
    'الحروف': { fr: 'Lettres', tif: 'ⵜⵉⵎⵉⵜⴰⵔ' },
    'المعجم المصوّر': { fr: 'Lexique illustré', tif: 'ⴰⵎⴰⵡⴰⵍ ⵙ ⵜⵡⵍⴰⴼⵉⵏ' },
    'القصص المسموعة': { fr: 'Contes audio', tif: 'ⵜⵉⵎⵙⴰⵡⴰⵍⵉⵏ' },
    'الأرقام': { fr: 'Nombres', tif: 'ⵉⵎⴹⴰⵏ' },
    'الألعاب والاختبارات': { fr: 'Jeux et quiz', tif: 'ⵉⵍⴰⵄⴰⴱⵏ' },
    'الملفات التربوية': { fr: 'Documents pédagogiques', tif: 'ⵉⴼⵓⵢⵍⴰ ⵉⵙⵍⵎⴰⴷⵏ' },
    'هدف الدرس': { fr: 'Objectif de la leçon', tif: 'ⴰⵡⵜⵜⴰⵙ ⵏ ⵜⵎⵙⵉⵔⵜ' },
    'مفردات الدرس': { fr: 'Vocabulaire de la leçon', tif: 'ⴰⵎⴰⵡⴰⵍ ⵏ ⵜⵎⵙⵉⵔⵜ' },
    'تدريب': { fr: 'Exercice', tif: 'ⴰⵙⵏⵓⴱⴳ' },
    'الدرس السابق': { fr: 'Leçon précédente', tif: 'ⵜⴰⵎⵙⵉⵔⵜ ⵜⴰⵣⵡⴰⵔⵓⵜ' },
    'الدرس التالي': { fr: 'Leçon suivante', tif: 'ⵜⴰⵎⵙⵉⵔⵜ ⵜⴰⵍⴰⵏⵉⵜ' },
    'القصة السابقة': { fr: 'Conte précédent', tif: 'ⵜⴰⵏⴼⵓⵙⵜ ⵜⴰⵣⵡⴰⵔⵓⵜ' },
    'القصة التالية': { fr: 'Conte suivant', tif: 'ⵜⴰⵏⴼⵓⵙⵜ ⵜⴰⵍⴰⵏⵉⵜ' },
    'اسمع القصة': { fr: 'Écouter le conte', tif: 'ⵙⵍ ⵉ ⵜⵏⴼⵓⵙⵜ' },
    'كلمات من القصة': { fr: 'Mots du conte', tif: 'ⵉⵎⵉⴽⴽⵉ ⵏ ⵜⵏⴼⵓⵙⵜ' },
    'طباعة / PDF': { fr: 'Imprimer / PDF', tif: 'ⵙⵙⵉⴳⵣ' },
    'تنزيل PNG': { fr: 'Télécharger PNG', tif: 'ⴰⴳⵎ ⵏ PNG' },
    'تفريغ': { fr: 'Vider', tif: 'ⵙⴼⴰⵔⴳ' },
    'نسخة PDF جاهزة': { fr: 'PDF prêt', tif: 'PDF ⵉⵡⴷⵏ' },
    'تحميل PDF': { fr: 'Télécharger PDF', tif: 'ⴰⴳⵎ ⵏ PDF' },
    'طباعة البطاقة': { fr: 'Imprimer la carte', tif: 'ⵙⵙⵉⴳⵣ ⵜⴰⴽⴰⵕⴹⴰ' },
    'الاسم بالعربية': { fr: 'Nom en arabe', tif: 'ⵉⵙⵎ ⵙ ⵜⵄⵕⴰⴱⵜ' },
    'الاسم بتيفيناغ': { fr: 'Nom en tifinagh', tif: 'ⵉⵙⵎ ⵙ ⵜⵉⴼⵉⵏⴰⵖ' },
    'الاسم بالفرنسية': { fr: 'Nom en français', tif: 'ⵉⵙⵎ ⵙ ⵜⴼⵕⴰⵏⵙⵉⵙⵜ' },
    'المؤسسة': { fr: 'Établissement', tif: 'ⵜⴰⵎⴰⵡⴰⵙⵜ' },
    'المادة': { fr: 'Matière', tif: 'ⵜⴰⵙⴳⴰ' },
    'المستوى': { fr: 'Niveau', tif: 'ⴰⵙⵡⵉⵔ' },
    'السنة الدراسية': { fr: 'Année scolaire', tif: 'ⴰⵙⴳⴳⵯⴰⵙ ⵏ ⵜⵉⵏⵎⵍ' },
    'ابحث في الموقع': { fr: 'Rechercher sur le site', tif: 'ⵙⵉⴳⵣⵉ ⴳ ⵓⵙⵉⵜ' },
    'لا نتيجة': { fr: 'Aucun résultat', tif: 'ⵓⵔ ⵉⵍⵍⴰ ⵓⵣⵎⵎⴻⵍ' },
    'الكلمات': { fr: 'Mots', tif: 'ⵉⵎⵉⴽⴽⵉ' },
    'الجمل': { fr: 'Phrases', tif: 'ⵜⵉⵡⵉⵏⴰⵢⵉⵏ' },
    'الاستماع والتحدث': { fr: 'Écouter et parler', tif: 'ⵜⵉⵙⵍⵉⵜ ⴷ ⵜⵎⵙⴰⵡⴰⵍⵜ' },
    'القراءة': { fr: 'Lecture', tif: 'ⵜⵉⵖⵔⵉ' },
    'الكتابة': { fr: 'Écriture', tif: 'ⵜⵉⵔⵔⴰ' },
    'الظواهر اللغوية': { fr: 'Faits de langue', tif: 'ⵜⵉⵎⵉⵜⴰⵔ ⵜⵓⵜⵍⴰⵢⵜ' },
    'نطق': { fr: 'Écouter', tif: 'ⵙⵍ' },
    'الرئيسية': { fr: 'Accueil', tif: 'ⴰⵙⵏⵓⴱⴳ' }
  };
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
    $$('.lang button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.lang === lang)));
  }
  $$('.lang button').forEach((b) => b.onclick = () => {
    lang = b.dataset.lang; localStorage.setItem('aslmd-lang', lang); translateAll();
  });
  translateAll();

  /* ---------------- search ---------------- */
  const qEl = $('#q');
  function search(term) {
    const q = (term || '').trim().toLowerCase();
    const box = $('#results');
    if (!box) return;
    if (!q) { box.innerHTML = ''; return; }
    const hit = (s) => (s || '').toString().toLowerCase().includes(q);
    const words = (D.words || []).filter((w) => hit(w.ar) || hit(w.fr) || hit(w.l) || hit(w.t));
    const letters = (D.letters || []).filter((l) => hit(l.c) || hit(l.name) || hit(l.ar));
    const lessons = (D.lessons || []).map((l, i) => ({ l, i })).filter(({ l }) => hit(l.title) || hit(l.obj) || hit(l.axis));
    const stories = (D.stories || []).map((s, i) => ({ s, i })).filter(({ s }) => hit(s.title) || hit(s.body) || hit(s.moral));
    const posts = (D.posts || []).filter((p) => hit(p.title) || p.body.join(' ').toLowerCase().includes(q));
    let out = '';
    const group = (title, n, items) => n ? `<div class="result-group"><h2>${title} (${n})</h2><div class="items">${items}</div></div>` : '';
    out += group('الكلمات', words.length, words.slice(0, 24).map((w) => `<a class="item" href="words.html#${encodeURIComponent(w.t)}">
        <div class="pic">${w.im && w.im[0] === 'img' ? `<img src="img/${w.im[1]}" alt="" loading="lazy">` : ''}</div>
        <div><div class="t">${w.t}</div><div class="lat">${w.l}</div><div class="ar">${w.ar}</div><div class="fr">${w.fr}</div></div></a>`).join(''));
    out += group('الحروف', letters.length, letters.map((l) => `<a class="item" href="letters.html"><div><div class="t">${l.c}</div>
        <div class="ar">${l.name} — ${l.ar || ''}</div></div></a>`).join(''));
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

  /* ---------------- timetable ---------------- */
  const tt = $('#ttTable');
  if (tt) {
    const key = 'aslmd-tt';
    const saved = JSON.parse(localStorage.getItem(key) || '{}');
    const save = (k, v) => {
      const st = JSON.parse(localStorage.getItem(key) || '{}');
      st[k] = v; localStorage.setItem(key, JSON.stringify(st));
    };
    $$('[data-r]', tt).forEach((td) => {
      const k = td.dataset.r + '-' + td.dataset.c + '-' + td.dataset.f;
      if (saved[k]) td.textContent = saved[k];
      td.addEventListener('input', () => save(k, td.textContent.trim()));
    });
    $$('select.subj', tt).forEach((sel) => {
      const td = sel.closest('td');
      const k = 's-' + sel.dataset.r + '-' + sel.dataset.c;
      if (saved[k]) { sel.value = saved[k]; td.dataset.s = saved[k]; }
      sel.onchange = () => { td.dataset.s = sel.value; save(k, sel.value); };
    });
    ['ttName', 'ttSchool', 'ttYear', 'ttDir'].forEach((id) => {
      const el = $('#' + id);
      if (!el) return;
      const v = localStorage.getItem('aslmd-' + id);
      if (v) el.textContent = v;
      el.addEventListener('input', () => localStorage.setItem('aslmd-' + id, el.textContent));
    });
    $('#ttPrint').onclick = () => window.print();
    $('#ttClear').onclick = () => {
      if (!confirm('تفريغ الجدول؟')) return;
      localStorage.removeItem(key);
      $$('[data-r]', tt).forEach((td) => td.textContent = '');
      $$('select.subj', tt).forEach((sel) => { sel.value = ''; sel.closest('td').dataset.s = ''; });
    };
    $('#ttPng').onclick = () => exportTablePng();
  }

  function exportTablePng() {
    const table = $('#ttTable');
    const trs = $$('tbody tr', table);
    const cols = 8;
    const cw = 132, rh = 74, brh = 26, pad = 30, headh = 78;
    let H = pad * 2 + headh;
    trs.forEach((tr) => { H += tr.classList.contains('brk') ? brh : rh; });
    H += 40;
    const W = pad * 2 + cw * cols;
    const c = document.createElement('canvas');
    const s = 2; c.width = W * s; c.height = H * s;
    const x = c.getContext('2d'); x.scale(s, s);
    x.fillStyle = '#fff'; x.fillRect(0, 0, W, H);
    const F = '"Cairo", "Noto Naskh Arabic", sans-serif';
    // ministry head
    x.fillStyle = '#111'; x.textBaseline = 'alphabetic';
    x.textAlign = 'right'; x.font = '700 13px ' + F;
    x.fillText('المملكة المغربية', W - pad, pad + 12);
    x.font = '400 11px ' + F; x.fillStyle = '#444';
    x.fillText('وزارة التربية الوطنية والتعليم الأولي والرياضة', W - pad, pad + 28);
    x.textAlign = 'left'; x.fillStyle = '#111'; x.font = '700 13px ' + F;
    x.fillText('الأكاديمية الجهوية للتربية والتكوين', pad, pad + 12);
    x.font = '400 11px ' + F; x.fillStyle = '#444';
    const dir = ($('#ttDir') || {}).textContent || '…………';
    x.fillText('المديرية الإقليمية: ' + dir, pad, pad + 28);
    x.strokeStyle = '#111'; x.lineWidth = 1.6;
    x.beginPath(); x.moveTo(pad, pad + 40); x.lineTo(W - pad, pad + 40); x.stroke();
    // title line
    const name = ($('#ttName') || {}).textContent || '';
    const school = ($('#ttSchool') || {}).textContent || '';
    const year = ($('#ttYear') || {}).textContent || '';
    x.textAlign = 'right'; x.fillStyle = '#111'; x.font = '600 12px ' + F;
    x.fillText('استعمال الزمن — الأستاذ(ة): ' + name, W - pad, pad + 60);
    x.textAlign = 'left'; x.font = '400 11px ' + F; x.fillStyle = '#444';
    x.fillText('المؤسسة: ' + school + '   —   السنة الدراسية: ' + year, pad, pad + 60);

    let y = pad + headh;
    const head = ['التوقيت', 'الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد'];
    x.strokeStyle = '#111'; x.lineWidth = 1.2;
    head.forEach((h, i) => {
      const cx = pad + i * cw;
      x.fillStyle = '#f1f3f5'; x.fillRect(cx, y, cw, 30); x.strokeRect(cx, y, cw, 30);
      x.fillStyle = '#111'; x.font = '700 11.5px ' + F; x.textAlign = 'center'; x.textBaseline = 'middle';
      x.fillText(h, cx + cw / 2, y + 15);
    });
    y += 30;
    trs.forEach((tr) => {
      if (tr.classList.contains('brk')) {
        const th = $('th', tr).textContent.trim();
        const td = $('td', tr).textContent.trim();
        x.fillStyle = '#f1f3f5'; x.fillRect(pad, y, cw, brh); x.strokeRect(pad, y, cw, brh);
        x.fillStyle = '#555'; x.font = '400 9.5px ' + F; x.textAlign = 'center';
        x.fillText(th, pad + cw / 2, y + brh / 2);
        x.fillStyle = '#f7f8f9'; x.fillRect(pad + cw, y, cw * (cols - 1), brh);
        x.strokeRect(pad + cw, y, cw * (cols - 1), brh);
        x.fillStyle = '#555'; x.font = '400 10.5px ' + F;
        x.fillText(td, pad + cw + (cw * (cols - 1)) / 2, y + brh / 2);
        y += brh; return;
      }
      const th = $('th', tr);
      const t1 = ($('small', th) || {}).textContent || '';
      x.strokeRect(pad, y, cw, rh);
      x.fillStyle = '#fafafa'; x.fillRect(pad, y, cw, rh); x.strokeRect(pad, y, cw, rh);
      x.fillStyle = '#111'; x.font = '600 9.5px ' + F; x.textAlign = 'center';
      x.fillText(th.childNodes[0].textContent.trim(), pad + cw / 2, y + rh / 2 - 7);
      x.fillStyle = '#555'; x.font = '400 9px ' + F;
      x.fillText(t1, pad + cw / 2, y + rh / 2 + 9);
      $$('td', tr).forEach((td, ci) => {
        const cx = pad + (ci + 1) * cw;
        x.strokeRect(cx, y, cw, rh);
        const COL = { a: '#e8f0ff', b: '#e9f7ef', c: '#fff6e5', d: '#f3ecff', e: '#ffecec', f: '#e6f7f8', g: '#f5f0e6', h: '#eef1f4' };
        const sel = td.querySelector('.subj');
        const sub = sel ? (sel.options[sel.selectedIndex] || {}).text : '';
        const lvl = (td.querySelector('.lvl') || {}).textContent || '';
        const col = td.dataset.s && COL[td.dataset.s];
        if (col) { x.fillStyle = col; x.fillRect(cx, y, cw, rh); }
        x.strokeRect(cx, y, cw, rh);
        x.textAlign = 'center'; x.fillStyle = '#111'; x.font = '700 10px ' + F;
        if (sub && sub !== '—') x.fillText(sub.slice(0, 18), cx + cw / 2, y + rh / 2 - 6);
        x.fillStyle = '#333'; x.font = '400 10px ' + F;
        if (lvl) x.fillText(lvl.slice(0, 20), cx + cw / 2, y + rh / 2 + 10);
      });
      y += rh;
    });
    x.fillStyle = '#666'; x.font = '10px ' + F; x.textAlign = 'center';
    x.fillText('تصميم الأستاذ أحمد الشرقاوي — كل الحقوق محفوظة 2026', W / 2, y + 22);
    const a = document.createElement('a');
    a.download = 'استعمال-الزمن.png'; a.href = c.toDataURL('image/png'); a.click();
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
          تصميم الأستاذ أحمد الشرقاوي — كل الحقوق محفوظة 2026</div>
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
      x.fillText('تصميم الأستاذ أحمد الشرقاوي — كل الحقوق محفوظة 2026', W / 2, H - 24);
      const a = document.createElement('a'); a.download = 'carte-enseignant.png'; a.href = c.toDataURL('image/png'); a.click();
      toast('نُزّلت البطاقة');
    };
  }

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
      host.innerHTML = `<div class="card"><div class="meta">سؤال ${qn} من ${total} · النتيجة ${score}</div>${prompt}
        <div class="row" style="margin-top:12px">${opts.map((o) => `<button class="mini" data-o="${o}" style="flex:1;padding:12px">${o}</button>`).join('')}</div></div>`;
      $$('.mini', host).forEach((b) => b.onclick = () => {
        const ok = b.dataset.o === correct;
        if (ok) score++;
        b.style.borderColor = ok ? '#2ec4b6' : '#ef4444';
        $$('.mini', host).forEach((x) => x.disabled = true);
        setTimeout(next, 420);
      });
    };
    next();
  }
})();
