(function () {
  // Topic filter and title search on the home page
  var list = document.getElementById('paper-list');
  if (list) {
    var cards = Array.prototype.slice.call(list.querySelectorAll('.paper-card'));
    var chips = Array.prototype.slice.call(document.querySelectorAll('#chips .chip'));
    var search = document.getElementById('paper-search');
    var count = document.getElementById('result-count');
    var empty = document.getElementById('empty');
    var topic = 'all';
    function apply() {
      var q = (search.value || '').trim().toLowerCase();
      var shown = 0;
      cards.forEach(function (c) {
        var okTopic = topic === 'all' || (' ' + c.dataset.topics + ' ').indexOf(' ' + topic + ' ') > -1;
        var okText = !q || c.dataset.title.indexOf(q) > -1;
        var show = okTopic && okText;
        c.hidden = !show;
        if (show) shown++;
      });
      count.textContent = shown + (shown === 1 ? ' paper' : ' papers');
      empty.hidden = shown !== 0;
    }
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        topic = chip.dataset.topic;
        chips.forEach(function (c) { c.setAttribute('aria-pressed', c === chip ? 'true' : 'false'); });
        apply();
      });
    });
    search.addEventListener('input', apply);
  }

  // Copy BibTeX
  document.querySelectorAll('[data-copy]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var el = document.querySelector(btn.getAttribute('data-copy'));
      var status = btn.parentNode.querySelector('.copy-status');
      var text = el ? el.textContent : '';
      function done(ok) { if (status) { status.textContent = ok ? 'Copied' : 'Press Ctrl+C to copy'; setTimeout(function () { status.textContent = ''; }, 2500); } }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); });
      } else {
        var range = document.createRange(); range.selectNodeContents(el);
        var sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(range);
        try { done(document.execCommand('copy')); } catch (e) { done(false); }
      }
    });
  });
})();
