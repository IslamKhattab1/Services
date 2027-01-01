/* Services storefront — theme, menu and the order builder (no payment on site). */
(function () {
  'use strict';
  var root = document.documentElement;
  var lang = root.getAttribute('lang') === 'en' ? 'en' : 'ar';

  /* theme */
  var themeBtn = document.querySelector('[data-theme-toggle]');
  function setTheme(t) {
    root.setAttribute('data-theme', t);
    try { localStorage.setItem('theme', t); } catch (e) {}
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', t === 'light' ? '#FFFFFF' : '#2B2D42');
  }
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      setTheme(root.getAttribute('data-theme') === 'light' ? 'dark' : 'light');
    });
  }
  setTheme(root.getAttribute('data-theme') === 'light' ? 'light' : 'dark');

  /* mobile menu */
  var menuBtn = document.querySelector('[data-menu]');
  var nav = document.getElementById('site-nav');
  if (menuBtn && nav) {
    menuBtn.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', function (ev) {
      if (ev.target.tagName === 'A') {
        nav.classList.remove('is-open');
        menuBtn.setAttribute('aria-expanded', 'false');
      }
    });
  }

  /* order builder */
  var card = document.getElementById('order-card');
  if (!card) return;
  var service = card.getAttribute('data-service') || '';
  var sumPkg = document.getElementById('sum-pkg');
  var sumAddons = document.getElementById('sum-addons');
  var sumTotal = document.getElementById('sum-total');
  var barTotal = document.getElementById('bar-total');
  var waLink = document.getElementById('wa-link');
  var mailLink = document.getElementById('mail-link');
  var form = document.getElementById('order-form');
  var phone = '201146349905';
  var email = 'islaamkhattab@gmail.com';

  var T = {
    ar: {
      intro: 'مرحبًا إسلام،',
      service: 'أريد طلب خدمة',
      pkg: 'الباقة',
      addons: 'الإضافات',
      none: 'بدون إضافات',
      total: 'الإجمالي التقديري',
      tail: 'سأرسل ملف البيانات والقرار المطلوب بعد تأكيد النطاق.',
      subject: 'طلب خدمة: '
    },
    en: {
      intro: 'Hello Islam,',
      service: 'I would like to order',
      pkg: 'Package',
      addons: 'Add-ons',
      none: 'No add-ons',
      total: 'Estimated total',
      tail: 'I will send the data file and the decision it should serve once the scope is confirmed.',
      subject: 'Service order: '
    }
  }[lang];

  function read() {
    var pkg = document.querySelector('input[name="pkg"]:checked');
    var adds = Array.prototype.slice.call(document.querySelectorAll('input[name="addon"]:checked'));
    var price = pkg ? parseInt(pkg.getAttribute('data-price'), 10) : 0;
    var labels = adds.map(function (a) { return a.getAttribute('data-label'); });
    var prices = adds.map(function (a) { return a.getAttribute('data-price'); });
    adds.forEach(function (a) { price += parseInt(a.getAttribute('data-price'), 10); });
    return {
      pkgLabel: pkg ? pkg.getAttribute('data-label') : '',
      pkgPrice: pkg ? parseInt(pkg.getAttribute('data-price'), 10) : 0,
      addonLabels: labels,
      addonPrices: prices,
      total: price
    };
  }

  function message(o) {
    return [
      T.intro,
      T.service + ': ' + service,
      T.pkg + ': ' + o.pkgLabel + ' — $' + o.pkgPrice,
      T.addons + ': ' + (o.addonPrices.length
        ? o.addonLabels.map(function (l, i) { return l + ' (+$' + o.addonPrices[i] + ')'; }).join(lang === 'ar' ? '، ' : ', ')
        : T.none),
      T.total + ': $' + o.total,
      T.tail
    ].join('\n');
  }

  function sync() {
    var o = read();
    if (sumPkg) sumPkg.textContent = o.pkgLabel;
    if (sumAddons) sumAddons.textContent = o.addonLabels.length ? o.addonLabels.join(lang === 'ar' ? '، ' : ', ') : T.none;
    if (sumTotal) sumTotal.textContent = '$' + o.total;
    if (barTotal) barTotal.textContent = '$' + o.total;
    var msg = message(o);
    if (waLink) waLink.setAttribute('href', 'https://wa.me/' + phone + '?text=' + encodeURIComponent(msg));
    if (mailLink) mailLink.setAttribute('href', 'mailto:' + email + '?subject=' + encodeURIComponent(T.subject + service) + '&body=' + encodeURIComponent(msg));
  }

  document.addEventListener('change', function (ev) {
    var n = ev.target && ev.target.getAttribute && ev.target.getAttribute('name');
    if (n === 'pkg' || n === 'addon') sync();
  });
  document.addEventListener('input', function (ev) {
    var n = ev.target && ev.target.getAttribute && ev.target.getAttribute('name');
    if (n === 'pkg' || n === 'addon') sync();
  });
  sync();

  /* mobile bar -> scroll to the order card */
  var jump = document.querySelector('[data-scroll-order]');
  if (jump) {
    jump.addEventListener('click', function () {
      var target = document.getElementById('packages') || card;
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  }

  var year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();
})();

/* gallery thumbnails */
(function () {
  var main = document.getElementById('gallery-main');
  if (!main) return;
  document.querySelectorAll('.thumb').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var src = btn.getAttribute('data-shot');
      if (src) main.setAttribute('src', src);
      document.querySelectorAll('.thumb').forEach(function (b) { b.classList.remove('is-on'); });
      btn.classList.add('is-on');
    });
  });
})();

/* reveal the rest of the reviews */
(function () {
  var btn = document.querySelector('[data-revs-toggle]');
  var more = document.getElementById('revs-more');
  if (!btn || !more) return;
  btn.addEventListener('click', function () {
    more.hidden = false;
    btn.hidden = true;
  });
})();
