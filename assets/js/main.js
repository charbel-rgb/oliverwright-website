/* Oliver Wright — site script */
(function () {
  window.dataLayer = window.dataLayer || [];
  function track(event, data) { try { window.dataLayer.push(Object.assign({ event: event }, data || {})); } catch (e) {} }

  // Mobile nav
  var burger = document.querySelector('.burger');
  var nav = document.getElementById('nav');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.body.style.overflow = open ? 'hidden' : '';
      document.body.classList.toggle('menu-open', open);
    });
  }
  document.querySelectorAll('.dd > button').forEach(function (b) {
    b.addEventListener('click', function () {
      var dd = b.parentElement; var open = dd.classList.toggle('open');
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });

  // Footer year
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Track phone + email clicks (Google Ads / GA4 conversions)
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="tel:"],a[href^="mailto:"]');
    if (!a) return;
    track(a.href.indexOf('tel:') === 0 ? 'phone_click' : 'email_click', { link_url: a.href, page: location.pathname });
  });

  // Remember where the lead came from (UTMs, gclid, fbclid, landing page)
  var keys = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'fbclid'];
  var src = {};
  try { src = JSON.parse(sessionStorage.getItem('ow_src') || '{}'); } catch (e) { src = {}; }
  var qs = new URLSearchParams(location.search);
  keys.forEach(function (k) { if (qs.get(k)) src[k] = qs.get(k); });
  if (!src.landing_page) src.landing_page = location.pathname;
  if (!src.referrer && document.referrer && document.referrer.indexOf(location.hostname) === -1) src.referrer = document.referrer;
  try { sessionStorage.setItem('ow_src', JSON.stringify(src)); } catch (e) {}

  // Lead forms
  var live = /oliverwright\.com\.au$/.test(location.hostname) || /netlify\.app$/.test(location.hostname);
  document.querySelectorAll('form.lead-form').forEach(function (form) {
    var setField = function (k, v) {
      var i = form.querySelector('input[name="' + k + '"]');
      if (!i) { i = document.createElement('input'); i.type = 'hidden'; i.name = k; form.appendChild(i); }
      i.value = v;
    };
    Object.keys(src).forEach(function (k) { setField(k, src[k]); });
    setField('page', location.pathname);

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = form.querySelector('.form-msg');
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var btn = form.querySelector('button[type=submit]');
      if (btn) { btn.disabled = true; btn.textContent = 'Sending…'; }
      var body = new URLSearchParams(new FormData(form)).toString();
      var done = function () {
        track('generate_lead', { form_name: form.getAttribute('name'), project_type: (form.querySelector('[name=project_type]') || {}).value || '' });
        location.href = 'thank-you.html';
      };
      if (!live) { done(); return; } // preview: skip network
      fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: body })
        .then(function (r) { if (!r.ok) throw new Error(r.status); done(); })
        .catch(function () {
          if (btn) { btn.disabled = false; btn.textContent = 'Try again'; }
          if (msg) { msg.textContent = 'Sorry, your enquiry did not send. Please call us on 02 9055 9563 or email enquiries@oliverwright.com.au.'; msg.classList.add('show'); }
        });
    });
  });
})();

/* Gallery: filters + lightbox */
(function () {
  var gal = document.querySelector('.gallery'); if (!gal) return;
  var items = Array.prototype.slice.call(gal.querySelectorAll('.gi'));
  document.querySelectorAll('.filters button').forEach(function (b) {
    b.addEventListener('click', function () {
      document.querySelectorAll('.filters button').forEach(function (x) { x.classList.toggle('on', x === b); });
      var f = b.getAttribute('data-f');
      items.forEach(function (it) { it.hidden = !(f === 'all' || it.getAttribute('data-cat') === f); });
    });
  });
  var dlg = document.querySelector('.lightbox'); if (!dlg) return;
  var img = dlg.querySelector('img'), cap = dlg.querySelector('figcaption'), cur = 0;
  function visible() { return items.filter(function (it) { return !it.hidden; }); }
  function show(it) {
    var i = it.querySelector('img'); img.src = it.querySelector('.gopen').getAttribute('data-full') || i.src; img.alt = i.alt;
    var fc = it.querySelector('figcaption'); cap.textContent = fc.querySelector('b').textContent + ' · ' + fc.textContent.replace(fc.querySelector('b').textContent, '');
    cur = visible().indexOf(it);
  }
  function step(d) { var v = visible(); if (!v.length) return; show(v[(cur + d + v.length) % v.length]); }
  items.forEach(function (it) {
    it.querySelector('.gopen').addEventListener('click', function () {
      show(it);
      if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
    });
  });
  dlg.querySelector('.lb-x').addEventListener('click', function () { dlg.close(); });
  dlg.querySelector('.lb-p').addEventListener('click', function () { step(-1); });
  dlg.querySelector('.lb-n').addEventListener('click', function () { step(1); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') step(1); if (e.key === 'ArrowLeft') step(-1); });
})();
