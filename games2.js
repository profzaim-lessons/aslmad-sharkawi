/* Per-lesson game engine: 4 question types, feedback, score, progress, restart. */
(function () {
  var G = window.GAME || { qs: [] };
  var i = 0, score = 0, lock = false;
  var qEl = document.getElementById('gq'), oEl = document.getElementById('gopts'),
      fEl = document.getElementById('gfb'), pEl = document.getElementById('gprog'),
      sEl = document.getElementById('gscore'), nEl = document.getElementById('gnext'),
      rEl = document.getElementById('grestart');
  if (!qEl) return;

  function shuffle(a) { for (var k = a.length - 1; k > 0; k--) { var j = Math.floor(Math.random() * (k + 1)); var t = a[k]; a[k] = a[j]; a[j] = t; } return a; }

  function render() {
    lock = false;
    var q = G.qs[i];
    pEl.textContent = 'سؤال ' + (i + 1) + ' من ' + G.qs.length;
    sEl.textContent = 'النتيجة: ' + score;
    fEl.textContent = ''; nEl.hidden = true; oEl.innerHTML = '';
    if (q.type === 'pic') {
      qEl.innerHTML = 'اختر الصورة: <span class="tif">' + q.q + '</span>' + (q.l ? ' <small>(' + q.l + ')</small>' : '');
    } else if (q.type === 'word') {
      qEl.innerHTML = '<img src="img/' + q.img + '" alt="" style="width:100%;max-width:340px;height:200px;object-fit:cover;border-radius:14px;display:block;margin:0 auto 10px">اختر الكلمة الصحيحة';
    } else if (q.type === 'order') {
      qEl.innerHTML = 'رتّب الحروف لتكوين كلمة «' + q.ar + '»';
    } else {
      qEl.innerHTML = q.ar || 'أي كلمة لا تنتمي؟';
    }
    var opts = shuffle(q.opts.slice());
    opts.forEach(function (o) {
      var b = document.createElement('button');
      b.className = 'gopt';
      if (q.type === 'pic') {
        b.innerHTML = '<img src="img/' + o.img + '" alt="" loading="lazy"><div class="tt2 tif">' + (o.t || '') + '</div>';
      } else if (q.type === 'word') {
        b.innerHTML = '<div class="tt2 tif">' + o.t + '</div>' + (o.l ? '<div class="meta">' + o.l + '</div>' : '');
      } else if (q.type === 'order') {
        b.innerHTML = '<div class="tt2 tif" style="letter-spacing:2px">' + o.t + '</div>';
      } else {
        b.innerHTML = '<div class="tt2 tif">' + o.t + '</div>' + (o.ar ? '<div class="meta">' + o.ar + '</div>' : '');
      }
      b.addEventListener('click', function () { answer(b, o, q); });
      oEl.appendChild(b);
    });
  }

  function answer(btn, o, q) {
    if (lock) return;
    lock = true;
    var all = oEl.querySelectorAll('.gopt');
    for (var k = 0; k < all.length; k++) { all[k].disabled = true; }
    var right = null;
    q.opts.forEach(function (x) { if (x.ok) right = x; });
    if (o.ok) {
      score++;
      btn.classList.add('ok');
      fEl.innerHTML = '<span style="color:#3ddc84">إجابة صحيحة ✓</span>';
    } else {
      btn.classList.add('bad');
      for (var m = 0; m < all.length; m++) {
        if (q.opts[m] && all[m]) { /* order differs after shuffle; find by text */ }
      }
      var correctTxt = right ? (right.t || '') : '';
      var marked = false;
      for (var n2 = 0; n2 < all.length; n2++) {
        if (!marked && all[n2].textContent.indexOf(correctTxt) > -1 && correctTxt) { all[n2].classList.add('ok'); marked = true; }
      }
      fEl.innerHTML = '<span style="color:#ff7b72">إجابة خاطئة — الصحيح: <span class="tif">' + correctTxt + '</span></span>';
    }
    sEl.textContent = 'النتيجة: ' + score;
    setTimeout(function () {
      if (i < G.qs.length - 1) { nEl.hidden = false; }
      else { finish(); }
    }, 600);
  }

  function finish() {
    qEl.innerHTML = 'انتهت اللعبة — نتيجتك ' + score + ' من ' + G.qs.length;
    oEl.innerHTML = ''; fEl.textContent = ''; nEl.hidden = true;
    pEl.textContent = 'اللعبة كاملة';
  }

  nEl.addEventListener('click', function () { if (i < G.qs.length - 1) { i++; render(); } });
  rEl.addEventListener('click', function () { i = 0; score = 0; render(); });
  render();
})();
