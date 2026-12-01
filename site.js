/* ANLACO — the site's only JavaScript, shared by every language.
   Optional by design: without it every link still works.

   1. The language switch remembers the visitor's choice, so the root page
      sends them back to it next time.
   2. Solder's download button points at the installer for the visitor's
      system. The texts come from data-* attributes on #solder-dl, so each
      language writes its own. It also asks GitHub for the newest release:
      every <li data-asset="regex"> follows it, so a new version reaches both
      languages without editing them. If that request fails, the links
      written in the HTML stay. */
(function () {
  var links = document.querySelectorAll('a[data-lang]');
  for (var i = 0; i < links.length; i++) {
    links[i].addEventListener('click', function () {
      try { localStorage.setItem('lang', this.getAttribute('data-lang')); } catch (e) {}
      // Keep the visitor on the same section in the other language.
      if (location.hash && this.href.indexOf('#') < 0) this.href += location.hash;
    });
  }

  var box = document.getElementById('solder-dl');
  if (!box) return;
  var d = box.dataset;
  var main = box.querySelector('.dl-main');
  var hint = box.querySelector('.dl-hint');
  var mine = { windows: box.querySelector('li[data-os="windows"]'),
               linux:   box.querySelector('li[data-os="linux"][data-pick]') };

  function detectOS() {
    var p = ((navigator.userAgentData && navigator.userAgentData.platform) ||
             navigator.platform || '') + ' ' + navigator.userAgent;
    if (/android|iphone|ipad|ipod/i.test(p)) return 'mobile';
    if (/mac/i.test(p)) return 'mac';  // before "win": macOS strings can say "Darwin"
    if (/win/i.test(p)) return 'windows';
    if (/linux|x11|cros/i.test(p)) return 'linux';
    return 'other';
  }
  var os = detectOS();

  function apply() {
    var all = box.querySelectorAll('li.dl-mine');
    for (var k = 0; k < all.length; k++) all[k].classList.remove('dl-mine');
    var li = mine[os];
    if (li) {
      main.href = li.querySelector('a').href;
      main.textContent = os === 'windows' ? d.labelWindows : d.labelLinux;
      li.classList.add('dl-mine');
      hint.textContent = ' · ' + li.querySelector('span').textContent +
        (os === 'windows' ? ' · ' + d.hintWindows : '');
    } else {
      main.href = 'https://github.com/anlaco/solder/releases';
      main.textContent = d.labelDefault;
      hint.textContent = os === 'mac' ? ' · ' + d.hintMac
                       : os === 'mobile' ? ' · ' + d.hintMobile : '';
    }
  }
  apply();

  if (!window.fetch) return;
  fetch('https://api.github.com/repos/anlaco/solder/releases?per_page=1')
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (list) {
      var rel = list && list[0];
      if (!rel || !rel.assets) return;
      var items = box.querySelectorAll('li[data-asset]');
      for (var k = 0; k < items.length; k++) {
        var re = new RegExp(items[k].getAttribute('data-asset'));
        var asset = rel.assets.filter(function (x) { return re.test(x.name); })[0];
        if (!asset) return;  // naming changed: keep the written links
        var span = items[k].querySelector('span');
        items[k].querySelector('a').href = asset.browser_download_url;
        if (span && !items[k].hasAttribute('data-nosize')) {
          span.textContent = span.textContent.split(' · ')[0] + ' · ' +
            Math.max(1, Math.round(asset.size / 1048576)) + ' MB';
        }
      }
      var v = document.querySelectorAll('.dl-version');
      for (var j = 0; j < v.length; j++) v[j].textContent = rel.tag_name;
      apply();
    })
    .catch(function () {});
})();
