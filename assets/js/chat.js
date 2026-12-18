/* Oliver Wright — website chat assistant.
   AI mode: messages go to /api/chat (Netlify Function -> Claude), which answers from Oliver Wright's
   own content and returns contact details when the visitor shares them.
   Fallback mode (AI not set up, or offline): answers from the built-in KB below.
   Leads are always confirmed by the visitor (privacy consent) and sent as the Netlify form "chat-lead"
   -> set its email notification to accounts@oliverwright.com.au in Netlify. */
(function () {
  var root = document.getElementById('owchat');
  var fab = document.querySelector('.fab-chat');
  if (!root || !fab) return;

  var PHONE = '02 9055 9563', TEL = '+61290559563', MOBILE = '0447 069 931';
  var WA = 'https://wa.me/61447069931?text=' + encodeURIComponent("Hi Oliver Wright, I'd like to enquire about a project.");
  var TEAM_EMAIL = 'accounts@oliverwright.com.au';

  // ---------- knowledge base (from Oliver Wright's website content) ----------
  // k: keywords (any match scores); a: answer (plain text, links as [text](url)); lead: offer consultation after answering
  var KB = [
    { id: 'services', k: ['service', 'services', 'what do you do', 'offer', 'build what', 'what do you build', 'specialise', 'specialize'],
      a: 'We specialise in custom-built homes, duplexes and multi-unit residential developments. We also offer project management, construction management, design management, and project marketing, sales and development finance support. [See all services](services.html)' },
    { id: 'vsproject', k: ['project home', 'volume builder', 'display home', 'difference between', 'why choose', 'why should i', 'supervised', 'unsupervised', 'supervision', 'prefab', 'frame cut', 'quality control', 'compare builders', 'cheaper builder'],
      a: 'Great question. We run every job as a supervised build: our own site manager runs the site every day, and nothing moves to the next stage until it is checked, on top of the mandatory certifier and engineer inspections. Our framing is cut and built on site, and we roof and wrap frames quickly to limit weather exposure. On the Central Coast, Lake Macquarie and Newcastle, our custom duplexes are often closer in price to project homes than people expect. [Read: Supervised build vs project home](supervised-custom-build-vs-project-home.html)', lead: true },
    { id: 'custom', k: ['custom', 'bespoke', 'luxury home', 'new home', 'dream home', 'one-off', 'architect designed', 'house'],
      a: 'Crafted living, no compromises. Every Oliver Wright home is designed around its site and your lifestyle, with architecturally led design, high-end materials and finishes, and precision building that stands the test of time. [Custom homes](custom-home-builder.html)', lead: true },
    { id: 'duplex', k: ['duplex', 'dual occupancy', 'dual occ', 'two homes', 'granny', 'split block'],
      a: 'Duplexes are about maximising value without sacrificing design or quality. We deliver duplex homes that feel like high-end standalone residences, from feasibility and approvals through to construction and Torrens or strata title subdivision. [Duplexes](duplex-builder.html)', lead: true },
    { id: 'units', k: ['townhouse', 'multi-unit', 'multi unit', 'units', 'apartment', 'development', 'developer', 'terrace', 'manor'],
      a: 'We specialise in medium-density residential developments: townhouses, terraces and boutique apartments. From site cut to occupation certificate we manage the whole build with transparency, on time and on budget. [Multi-unit developments](multi-unit-developments.html)', lead: true },
    { id: 'kdr', k: ['knock down', 'knockdown', 'demolish', 'demolition', 'rebuild'],
      a: 'Yes, we do knockdown rebuilds. We manage demolition, approvals, service disconnections and the new build, so you deal with one team. Many clients knock down and build a duplex. Happy to look at your site.', lead: true },
    { id: 'cost', k: ['cost', 'price', 'how much', 'quote', 'budget', 'per square', 'sqm', 'expensive', 'estimate', 'rates', 'fee'],
      a: 'Every site and design is different, so we never guess a price. Costs depend on size, site conditions, design and finishes. Our first consultation is free. We review your site and brief and give you a realistic budget range before you spend money on design.', lead: true },
    { id: 'time', k: ['how long', 'timeframe', 'time frame', 'duration', 'months', 'when can you start', 'start date', 'program', 'schedule'],
      a: 'It depends on the approval pathway and the size of the build. Design and approvals typically take several months, and we give you a realistic construction program before you sign and report against it throughout.', lead: true },
    { id: 'areas', k: ['area', 'where', 'location', 'suburb', 'sydney', 'central coast', 'newcastle', 'hunter', 'maitland', 'cessnock', 'wollongong', 'illawarra', 'gosford', 'lake macquarie', 'parramatta', 'shellharbour', 'kiama', 'regional'],
      a: 'We build across Sydney, the Central Coast, Newcastle and Lake Macquarie, the Hunter Valley, and Wollongong and the Illawarra. If your site is elsewhere in NSW, ask us. We consider select projects further afield.' },
    { id: 'process', k: ['process', 'steps', 'how does it work', 'how do i start', 'get started', 'first step', 'procedure'],
      a: 'Our process: 1) discovery and feasibility, 2) design and approvals, 3) itemised pricing and a Home Building Act compliant contract, 4) construction with a dedicated project manager and regular updates, 5) handover, Occupation Certificate and warranty support.', lead: true },
    { id: 'licence', k: ['licence', 'license', 'licensed', 'insured', 'insurance', 'hbcf', 'icare', 'registered', 'abn'],
      a: 'Yes. Oliver Wright (Golden Sons Pty Ltd trading as Oliver Wright) holds NSW Contractor Licence No. 490634C, ABN 63 609 503 120. Home Building Compensation Fund cover is arranged for eligible residential contracts over $20,000 before any money is taken.' },
    { id: 'deposit', k: ['deposit', 'payment', 'progress payment', 'pay', 'instalment', 'installment'],
      a: 'Under NSW law the maximum deposit for residential building work is 10% of the contract price, and HBCF insurance must be in place first. Progress payments are tied to completed stages set out in your contract.' },
    { id: 'warranty', k: ['warranty', 'warranties', 'defect', 'guarantee', 'aftercare', 'after care', 'maintenance'],
      a: 'All our projects comply with Australian building codes and include the statutory warranties: 6 years for major defects and 2 years for other defects. Our Aftercare Team, led by Jolene Bailey, coordinates post-completion support.' },
    { id: 'approvals', k: ['approval', 'da', 'cdc', 'council', 'permit', 'planning', 'complying development', 'certifier', 'zoning', 'zone'],
      a: 'We manage approvals end to end: a Development Application through council, or a Complying Development Certificate where your design meets the code. We will recommend the fastest suitable pathway for your site.', lead: true },
    { id: 'lot', k: ['lot size', 'block size', 'frontage', 'subdivide', 'subdivision', 'torrens', 'strata', 'can i build', 'my block', 'my land', 'width'],
      a: 'Whether you can build a duplex depends on zoning, lot size, frontage and your council\'s controls. Under NSW\'s low and mid-rise housing rules, nominated areas use a 450 m² minimum lot and 12 m width. Elsewhere, council rules apply. Send us your address and we will check it. [Read our guide](can-i-build-a-duplex-on-my-block-nsw.html)', lead: true },
    { id: 'finance', k: ['finance', 'loan', 'funding', 'lender', 'bank', 'mortgage', 'capital', 'investor', 'equity'],
      a: 'We assist with development finance structuring, feasibility modelling and cost planning, and can introduce you to our trusted lenders and equity partners. This is general information, not financial advice. Please get independent advice for your situation.', lead: true },
    { id: 'design', k: ['architect', 'design', 'plans', 'drawings', 'interior', 'selections', 'finishes', 'colours', 'colors'],
      a: 'Both options work: we collaborate with your own architect, or our design management team guides the design from concept sketches to construction documents. Our Interior Design Lead, Jessica Henderson, helps with materials, finishes and colour palettes.', lead: true },
    { id: 'marketing', k: ['marketing', 'sell', 'sales', 'agent', 'buyers', 'display', 'launch', 'brand'],
      a: 'For developers we offer project marketing (positioning, branding, 3D visuals, launch) and project sales coordination with agents to reduce time on market and maximise value. [Development services](development-services.html)', lead: true },
    { id: 'pm', k: ['project management', 'construction management', 'manage my project', 'supervise', 'oversee', 'superintendent'],
      a: 'Our project management covers the whole lifecycle, including feasibility, approvals, consultant coordination and reporting. Construction management covers the build itself: site supervision, contractor procurement, quality and cost control. [Project management](project-management.html)', lead: true },
    { id: 'team', k: ['team', 'who', 'owner', 'director', 'charbel', 'dominique', 'antonio', 'john', 'adam', 'jolene', 'neil', 'jessica', 'staff'],
      a: 'Oliver Wright is led by Charbel Hawi (Managing Director), a licensed builder and registered Building Practitioner with over 15 years\' experience, together with Dominique Hawi, Antonio Elhawy, John Ricci, Adam Sandler, Jolene Bailey, Neil McDonald and Jessica Henderson. [Meet the team](executive-team.html)' },
    { id: 'contact', k: ['contact', 'phone', 'call', 'email', 'office', 'address', 'hours', 'open', 'whatsapp', 'number', 'talk to someone', 'speak to'],
      a: 'Call us on ' + PHONE + ', mobile or WhatsApp ' + MOBILE + ', or email admin@oliverwright.com.au. We\'re available Mon–Fri 7am–5pm. Or leave your details here and we will contact you within 24 hours.', lead: true },
    { id: 'projects', k: ['project', 'projects', 'portfolio', 'gallery', 'example', 'photos', 'previous work', 'gorokan', 'past work'],
      a: 'Have a look at our [gallery](gallery.html): kitchens, bathrooms, living spaces and façades from our homes, including custom duplexes in Gorokan and Summerland Point on the Central Coast.' },
    { id: 'history', k: ['history', 'name', 'oliver wright', 'ernest', 'legacy', 'story', 'founder', 'since'],
      a: 'Our name honours Oliver Ernest Wright (1901–1975), an engineer and builder from 20th-century New York whose motto was "Do it right, or don\'t do it at all." [Read his story](about.html#biography)' },
    { id: 'consult', k: ['consultation', 'book', 'meeting', 'meet', 'appointment', 'site visit', 'call me', 'callback', 'call back', 'interested', 'enquire', 'enquiry', 'inquire'],
      a: 'Great, let\'s book your free consultation. I\'ll just take a few details.', capture: true },
    { id: 'jobs', k: ['job', 'career', 'hiring', 'work for you', 'employment', 'subcontract', 'subbie', 'trade', 'supplier', 'tender'],
      a: 'Thanks for your interest! Please email ' + TEAM_EMAIL + ' with your details, trade or role, and your licence and insurance information, and our team will be in touch.' },
    { id: 'thanks', k: ['thanks', 'thank you', 'cheers', 'bye', 'goodbye', 'great', 'awesome'],
      a: 'You\'re welcome! If anything else comes up, just ask, or call us on ' + PHONE + '.' },
    { id: 'hello', k: ['hi', 'hello', 'hey', 'good morning', 'good afternoon', 'g\'day', 'gday'],
      a: 'Hello! How can I help with your project today?' }
  ];
  var QUICK = [['Custom homes', 'custom'], ['Duplexes', 'duplex'], ['Costs', 'cost'], ['Areas we build', 'areas'], ['How it works', 'process'], ['Book a consultation', 'consult']];

  // ---------- state ----------
  var st = { msgs: [], step: null, lead: {}, asked: 0, offered: false, lastQ: '' };
  try { var saved = JSON.parse(sessionStorage.getItem('ow_chat') || 'null'); if (saved && saved.msgs) st = saved; } catch (e) {}
  function save() { try { sessionStorage.setItem('ow_chat', JSON.stringify(st)); } catch (e) {} }

  root.innerHTML =
    '<header class="chat-h"><div><b>Oliver Wright</b><span>We reply within 24 hours</span></div><button class="chat-x" type="button" aria-label="Close chat">×</button></header>' +
    '<div class="chat-log" role="log" aria-live="polite"></div>' +
    '<div class="chat-quick"></div>' +
    '<form class="chat-in"><label class="sr" for="chat-text">Your message</label><input id="chat-text" autocomplete="off" placeholder="Type your question…"><button type="submit" aria-label="Send">➤</button></form>' +
    '<p class="chat-note">AI assistant: general information only, not advice. <a href="privacy-policy.html">Privacy</a></p>';
  var log = root.querySelector('.chat-log'), quick = root.querySelector('.chat-quick'), form = root.querySelector('.chat-in'), input = root.querySelector('#chat-text');

  function esc(t) { return String(t).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function fmt(t) { return esc(t).replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, function (m, a, b) { return '<a href="' + b + '">' + a + '</a>'; }); }
  function render() {
    log.innerHTML = st.msgs.map(function (m) { return '<div class="msg ' + m.who + '">' + (m.who === 'bot' ? fmt(m.t) : esc(m.t)) + '</div>'; }).join('');
    log.scrollTop = log.scrollHeight;
  }
  function say(who, t) { st.msgs.push({ who: who, t: t }); save(); render(); }
  function chips(list) {
    quick.innerHTML = list.map(function (c, i) { return '<button type="button" data-i="' + i + '">' + esc(c[0]) + '</button>'; }).join('');
    Array.prototype.forEach.call(quick.querySelectorAll('button'), function (b) {
      b.addEventListener('click', function () { var c = list[+b.getAttribute('data-i')]; c[2] ? c[2]() : handle(c[0], c[1]); });
    });
  }
  function track(ev, d) { try { (window.dataLayer = window.dataLayer || []).push(Object.assign({ event: ev }, d || {})); } catch (e) {} }

  // ---------- matching ----------
  function norm(t) { return ' ' + t.toLowerCase().replace(/[^a-z0-9'\s-]/g, ' ').replace(/\s+/g, ' ') + ' '; }
  function match(t) {
    var n = norm(t), best = null, bs = 0;
    KB.forEach(function (it) {
      var sc = 0;
      it.k.forEach(function (k) { if (n.indexOf(' ' + k + ' ') > -1 || n.indexOf(' ' + k + 's ') > -1 || (k.length > 4 && n.indexOf(k) > -1)) sc += k.split(' ').length + 1; });
      if (it.id === 'hello' || it.id === 'thanks') sc = sc && n.trim().split(' ').length <= 4 ? sc : 0;
      if (sc > bs) { bs = sc; best = it; }
    });
    return best;
  }

  // ---------- lead capture ----------
  var STEPS = [
    ['name', 'What\'s your name?'],
    ['phone', 'Thanks {name}. What\'s the best phone number to reach you?'],
    ['email', 'And your email address?'],
    ['suburb', 'Which suburb is the project in? (Type "skip" if you\'re not sure yet.)'],
    ['consent', 'Last step: may Oliver Wright contact you about your enquiry and handle your details under our [Privacy Policy](privacy-policy.html)?']
  ];
  function startLead(reason) {
    st.step = 0; st.lead = { question: reason || st.lastQ || 'Consultation request' }; save();
    say('bot', STEPS[0][1]); chips([]);
  }
  function leadInput(t) {
    var key = STEPS[st.step][0], v = t.trim();
    if (key === 'phone' && v.replace(/\D/g, '').length < 8) { say('bot', 'That number looks a little short. Could you check it? (e.g. 0412 345 678)'); return; }
    if (key === 'email' && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v)) { say('bot', 'Could you double-check that email address?'); return; }
    if (key === 'suburb' && /^skip$/i.test(v)) v = '';
    st.lead[key] = v; st.step++; save();
    if (st.step < STEPS.length) {
      say('bot', STEPS[st.step][1].replace('{name}', (st.lead.name || '').split(' ')[0]));
      if (STEPS[st.step][0] === 'consent') chips([['Yes, I agree', '', function () { say('user', 'Yes, I agree'); st.lead.consent = 'yes'; save(); submitLead(); }], ['No thanks', '', function () { say('user', 'No thanks'); cancelLead(); }]]);
    }
  }
  function cancelLead() {
    st.step = null; st.lead = {}; save();
    say('bot', 'No problem. Your details haven\'t been sent. You can still call us on ' + PHONE + ' or message us on [WhatsApp](' + WA + ').');
    chips(QUICK);
  }
  function submitLead() {
    st.step = null; save(); chips([]);
    var src = {}; try { src = JSON.parse(sessionStorage.getItem('ow_src') || '{}'); } catch (e) {}
    var data = Object.assign({}, src, st.lead, {
      'form-name': 'chat-lead', project_type: st.lead.project_type || '',
      transcript: st.msgs.map(function (m) { return (m.who === 'bot' ? 'Assistant: ' : 'Visitor: ') + m.t; }).join('\n'),
      page: location.pathname
    });
    var ok = function () {
      track('generate_lead', { form_name: 'chat' });
      say('bot', 'Thank you, ' + (st.lead.name || '').split(' ')[0] + '! Your enquiry has been sent to our team and we\'ll be in touch within 24 hours. Anything else I can help with?');
      st.lead = {}; st.sent = true; save(); chips(QUICK);
    };
    if (!live) { ok(); return; }
    fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(data).toString() })
      .then(function (r) { if (!r.ok) throw 0; ok(); })
      .catch(function () { say('bot', 'Sorry, that didn\'t send. Please call ' + PHONE + ', WhatsApp ' + MOBILE + ' or email admin@oliverwright.com.au.'); chips(QUICK); });
  }

  // ---------- conversation ----------
  function kbHandle(text, forcedId) {
    st.lastQ = text;
    var it = forcedId ? KB.filter(function (x) { return x.id === forcedId; })[0] : match(text);
    if (!it) {
      say('bot', 'That\'s a great question for our team. Someone from the Oliver Wright office will contact you about it. Could I take your details?');
      chips([['Leave my details', '', function () { say('user', 'Leave my details'); startLead(text); }], ['Message on WhatsApp', '', function () { window.open(WA, '_blank', 'noopener'); }], ['Ask something else', '', function () { chips(QUICK); input.focus(); }]]);
      return;
    }
    say('bot', it.a);
    if (it.capture) { startLead(forcedId ? 'Consultation request' : 'Consultation request: ' + text); return; }
    st.asked++; save();
    if (it.lead && !st.offered || st.asked >= 3 && !st.offered) {
      st.offered = true; save();
      say('bot', 'Would you like a free, no-obligation consultation? I can pass your details to our team now.');
      chips([['Yes, book me in', '', function () { say('user', 'Yes, book me in'); startLead('Consultation request: ' + st.lastQ); }], ['Not yet', '', function () { say('user', 'Not yet'); say('bot', 'No worries. Ask me anything else.'); chips(QUICK); }]]);
    } else chips(QUICK);
  }

  // ---------- AI mode ----------
  var live = /oliverwright\.com\.au$/.test(location.hostname) || /netlify\.app$/.test(location.hostname) || window.__ow_live === true;
  var ai = live; // turns off automatically if the AI endpoint is not set up
  var busy = false;
  function typing(on) {
    var t = log.querySelector('.msg.typing');
    if (on && !t) { t = document.createElement('div'); t.className = 'msg bot typing'; t.innerHTML = '<span></span><span></span><span></span>'; log.appendChild(t); log.scrollTop = log.scrollHeight; }
    if (!on && t) t.remove();
  }
  function askConsent(lead) {
    st.lead = Object.assign({}, st.lead, lead || {});
    st.lead.question = [st.lead.summary, st.lead.team_question].filter(Boolean).join(' | Question for team: ');
    save();
    say('bot', 'Before I send your details to the team: may Oliver Wright contact you about your enquiry and handle your details under our [Privacy Policy](privacy-policy.html)?');
    chips([['Yes, send my details', '', function () { say('user', 'Yes, send my details'); st.lead.consent = 'yes'; save(); submitLead(); }], ['Not now', '', function () { say('user', 'Not now'); st.lead = {}; save(); say('bot', 'No problem, nothing has been sent. Ask me anything else.'); chips(QUICK); }]]);
  }
  function aiHandle(text) {
    busy = true; chips([]); typing(true);
    var history = st.msgs.filter(function (m) { return !m.local; }).map(function (m) { return { role: m.who === 'user' ? 'user' : 'assistant', content: m.t }; });
    fetch('/api/chat', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ messages: history }) })
      .then(function (r) { if (r.status === 404 || r.status === 503 || r.status === 405) throw 'off'; return r.json(); })
      .then(function (d) {
        typing(false); busy = false;
        if (!d || !d.reply) throw 'bad';
        say('bot', d.reply);
        if (d.lead && d.lead.name && (d.lead.phone || d.lead.email) && !st.sent) askConsent(d.lead); else chips(QUICK);
      })
      .catch(function (err) {
        typing(false); busy = false;
        if (err === 'off') { ai = false; kbHandle(text); return; }
        say('bot', 'Sorry, I\'m having trouble connecting. You can call us on ' + PHONE + ', WhatsApp ' + MOBILE + ', or leave your details and we\'ll contact you.');
        chips([['Leave my details', '', function () { say('user', 'Leave my details'); startLead(text); }]].concat(QUICK.slice(0, 3)));
      });
  }
  function handle(text, forcedId) {
    if (busy) return;
    if (st.step !== null && st.step !== undefined) { say('user', text); leadInput(text); return; }
    if (ai && !forcedId) { say('user', text); aiHandle(text); return; }
    if (ai && forcedId === 'consult') { say('user', text); startLead('Consultation request'); return; }
    if (ai && forcedId) { say('user', text); aiHandle(text); return; }
    say('user', text); kbHandle(text, forcedId);
  }

  form.addEventListener('submit', function (e) { e.preventDefault(); var t = input.value.trim(); if (!t) return; input.value = ''; handle(t); });
  function open() {
    root.hidden = false; fab.setAttribute('aria-expanded', 'true'); document.body.classList.add('chat-open');
    if (!st.msgs.length) { say('bot', 'Hi, welcome to Oliver Wright! I can answer questions about custom homes, duplexes, developments, costs, approvals and more. What are you planning?'); track('chat_open'); }
    else render();
    chips(st.step !== null && st.step !== undefined ? [] : QUICK);
    setTimeout(function () { input.focus(); }, 50);
  }
  function close() { root.hidden = true; fab.setAttribute('aria-expanded', 'false'); document.body.classList.remove('chat-open'); fab.focus(); }
  fab.addEventListener('click', function () { root.hidden ? open() : close(); });
  root.querySelector('.chat-x').addEventListener('click', close);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !root.hidden) close(); });
  document.querySelectorAll('[data-open-chat]').forEach(function (b) { b.addEventListener('click', function (e) { e.preventDefault(); open(); }); });
})();
