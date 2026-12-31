/* روائز الوحدة: تصحيح فوري بعد كل سؤال، نتيجة ونجوم في النهاية.
   window.TESTS = [{id, unit, title, qs:[{q, opts:[{t, ok}]}]}] */
(function () {
  var T = window.TESTS || [];

  function stars(pct) {
    var n = pct >= 0.9 ? 5 : pct >= 0.75 ? 4 : pct >= 0.6 ? 3 : pct >= 0.4 ? 2 : 1;
    var s = '';
    for (var i = 0; i < 5; i++) s += i < n ? '★' : '☆';
    return { n: n, s: s };
  }

  function shuffle(a) {
    for (var k = a.length - 1; k > 0; k--) {
      var j = Math.floor(Math.random() * (k + 1)), t = a[k]; a[k] = a[j]; a[j] = t;
    }
    return a;
  }

  function best(id) { return +(localStorage.getItem('aslmd-test-' + id) || 0); }

  function run(card, test) {
    var body = card.querySelector('.tbody');
    var startBtn = card.querySelector('[data-start]');
    var bestEl = card.querySelector('[data-best]');
    var i = 0, score = 0, total = test.qs.length;

    function showBest() {
      var b = best(test.id);
      bestEl.textContent = b ? 'أفضل نتيجة: ' + b + ' من ' + total : '';
    }

    function question() {
      if (i >= total) return done();
      var q = test.qs[i];
      var opts = shuffle(q.opts.slice());
      body.innerHTML = '<div class="card" style="background:var(--surface-2)">' +
        '<div class="meta qbar">سؤال ' + (i + 1) + ' من ' + total + ' · النتيجة ' + score + '</div>' +
        '<h3 style="font-size:15px;margin:8px 0 12px">' + q.q + '</h3>' +
        '<div class="row">' + opts.map(function (o) {
          return '<button class="mini" data-ok="' + (o.ok ? '1' : '0') + '" style="flex:1;min-width:46%;padding:12px">' + o.t + '</button>';
        }).join('') + '</div>' +
        '<div class="qres" aria-live="polite"></div>' +
        '<div class="row" style="margin-top:10px"><button class="btn primary" data-next hidden>السؤال التالي</button></div></div>';

      var btns = [].slice.call(body.querySelectorAll('.mini'));
      var fb = body.querySelector('.qres');
      var next = body.querySelector('[data-next]');
      btns.forEach(function (b) {
        b.onclick = function () {
          if (body.dataset.locked) return;
          body.dataset.locked = '1';
          var ok = b.dataset.ok === '1';
          if (ok) score++;
          b.classList.add(ok ? 'ok' : 'bad');
          btns.forEach(function (x) {
            if (x.dataset.ok === '1') x.classList.add('ok');
            x.disabled = true;
          });
          fb.className = 'qres ' + (ok ? 'good' : 'bad');
          fb.textContent = ok ? 'إجابة صحيحة ✓' : 'إجابة خاطئة — الصحيح: ' +
            btns.filter(function (x) { return x.dataset.ok === '1'; })[0].textContent;
          next.hidden = false;
          next.focus();
        };
      });
      next.onclick = function () { i++; body.dataset.locked = ''; question(); };
    }

    function done() {
      var pct = total ? score / total : 0;
      var st = stars(pct);
      var prev = best(test.id);
      if (score > prev) localStorage.setItem('aslmd-test-' + test.id, String(score));
      body.innerHTML = '<div class="card" style="background:var(--surface-2);text-align:center">' +
        '<div class="stars" aria-label="النجوم">' + st.s + '</div>' +
        '<h3 style="margin:6px 0">النتيجة: ' + score + ' من ' + total + '</h3>' +
        '<p class="meta">' + (pct >= 0.75 ? 'ممتاز، واصل!' : pct >= 0.5 ? 'جيد، أعد المحاولة لتحسين النتيجة.' : 'راجع الدرس ثم أعد المحاولة.') + '</p>' +
        '<div class="row" style="justify-content:center;margin-top:12px">' +
        '<button class="btn primary" data-again>أعد المحاولة</button>' +
        '<a class="btn ghost" href="unit-' + test.unit + '.html">دروس الوحدة</a></div></div>';
      body.querySelector('[data-again]').onclick = function () { i = 0; score = 0; showBest(); question(); };
      showBest();
    }

    startBtn.hidden = true;
    question();
  }

  document.querySelectorAll('[data-test]').forEach(function (card) {
    var test = T.filter(function (t) { return t.id === card.dataset.test; })[0];
    if (!test) return;
    var b = card.querySelector('[data-best]');
    var prev = best(test.id);
    if (prev && b) b.textContent = 'أفضل نتيجة: ' + prev + ' من ' + test.qs.length;
    card.querySelector('[data-start]').onclick = function () { run(card, test); };
  });
})();
