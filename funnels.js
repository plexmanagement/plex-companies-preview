/* Plex funnel layer: owner audit, GTB net-proceeds estimator, Sell · Lease · Hold.
   Posts to configurable SPOS endpoints. Blank endpoint or a failed request still
   finishes the quiz and offers email/phone follow-up. Never claims a send that
   did not get a 2xx. */
(function () {
  'use strict';
  var W = window, D = document;
  var CFG = W.PLEX_CONFIG || {};
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  function $(s, c) { return (c || D).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || D).querySelectorAll(s)); }
  function track(ev, p) {
    W.dataLayer = W.dataLayer || [];
    var o = { event: ev, page_path: location.pathname };
    if (p) for (var k in p) o[k] = p[k];
    W.dataLayer.push(o);
  }
  function money(n) {
    return '$' + Math.round(n || 0).toLocaleString('en-US');
  }
  function digits(v) { return String(v || '').replace(/\D/g, ''); }
  function attr() {
    try { return JSON.parse(localStorage.getItem('plex_attr') || '{}'); } catch (e) { return {}; }
  }
  function utmFill(form) {
    var a = attr(), lt = a.last_touch || {}, ft = a.first_touch || {};
    var qs = new URLSearchParams(location.search);
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'].forEach(function (k) {
      var el = form.querySelector('[name="' + k + '"]');
      if (el) el.value = qs.get(k) || lt[k] || ft[k] || '';
    });
    var purl = form.querySelector('[name="purl_id"]');
    if (purl) purl.value = qs.get('purl_id') || qs.get('purl') || qs.get('ref') || qs.get('code') || a.purl_code || lt.purl_id || lt.purl || ft.purl_id || ft.purl || '';
    var lid = form.querySelector('[name="lid"]');
    if (lid) lid.value = qs.get('lid') || lt.lid || ft.lid || '';
    var pg = form.querySelector('[name="page_url"]'); if (pg) pg.value = location.href.split('#')[0];
    var lp = form.querySelector('[name="landing_page"]'); if (lp) lp.value = (ft.landing_page || location.href.split('#')[0]);
    var rf = form.querySelector('[name="referrer"]'); if (rf) rf.value = D.referrer || '';
  }
  function payload(form) {
    var data = {};
    new FormData(form).forEach(function (v, k) { data[k] = typeof v === 'string' ? v.trim() : v; });
    data.consent = !!(form.elements.consent && form.elements.consent.checked);
    data.page = location.pathname;
    data.submittedAt = new Date().toISOString();
    return data;
  }
  function mailto(subject, body) {
    return 'mailto:info@plexmanagement.com?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
  }
  function tracking(p) {
    return {
      utm_source: p.utm_source || '',
      utm_medium: p.utm_medium || '',
      utm_campaign: p.utm_campaign || '',
      utm_content: p.utm_content || '',
      utm_term: p.utm_term || '',
      purl_id: p.purl_id || '',
      lid: p.lid || ''
    };
  }
  function postLead(endpoint, body) {
    return fetch(endpoint, {
      method: 'POST',
      mode: 'cors',
      headers: { 'Content-Type': 'text/plain;charset=UTF-8' },
      body: JSON.stringify(body)
    }).then(function (r) {
      if (!r.ok) throw new Error('status-' + r.status);
      return r.json().catch(function () { return { ok: true }; });
    }).then(function (res) {
      if (res && res.ok === false) throw new Error('rejected');
      return res;
    });
  }

  /* ---------- shared stepper ---------- */
  function bindFunnel(card, spec) {
    if (!card) return;
    var form = card.querySelector('form');
    if (!form) return;
    var steps = $$('.fn-step', form);
    var bar = form.querySelector('.g-bar');
    var barI = bar && bar.querySelector('i');
    var count = form.querySelector('.g-count');
    var names = $$('.g-names li', form);
    var back = form.querySelector('[data-back]');
    var next = form.querySelector('[data-next]');
    var submit = form.querySelector('[data-submit]');
    var sum = form.querySelector('[data-sum]');
    var done = card.querySelector('[data-done]');
    var fail = card.querySelector('[data-fail]');
    var mode = form.querySelector('[data-mode]');
    var cur = 0, sending = false, started = false;
    var endpoint = (CFG[spec.endpointKey] || '').trim();

    if (mode) {
      if (!endpoint) {
        mode.hidden = false;
        mode.textContent = 'The live intake endpoint is not configured yet. You still get the summary on this page, and you can email or call the team with the same answers.';
      } else {
        mode.hidden = true;
      }
    }

    function val(name) {
      var el = form.elements[name];
      if (!el) return '';
      if (el.length && el[0] && el[0].type === 'radio') {
        var c = form.querySelector('[name="' + name + '"]:checked');
        return c ? c.value : '';
      }
      return String(el.value || '').trim();
    }
    function setInvalid(field, on) {
      if (!field) return;
      field.classList.toggle('invalid', on);
    }
    function fieldOf(el) { return el && el.closest('.field'); }

    function validateStep(i) {
      var step = steps[i];
      var bad = null;
      spec.validate(i, val, form).forEach(function (item) {
        setInvalid(item.field, !item.ok);
        if (!item.ok && !bad) bad = item.focus;
      });
      if (bad) {
        sum.hidden = false;
        sum.textContent = 'Please finish the highlighted answer to continue.';
        if (bad.focus) bad.focus();
        return false;
      }
      sum.hidden = true;
      return true;
    }

    function show(i, focus) {
      cur = i;
      steps.forEach(function (s, k) { s.hidden = k !== i; });
      var n = steps.length;
      if (barI) barI.style.width = Math.round((i + 1) / n * 100) + '%';
      if (bar) bar.setAttribute('aria-valuenow', i + 1);
      if (count) count.textContent = 'Step ' + (i + 1) + ' of ' + n + ' · ' + (steps[i].getAttribute('data-label') || '');
      names.forEach(function (li, k) { li.className = k === i ? 'on' : (k < i ? 'ok' : ''); });
      back.hidden = i === 0;
      next.hidden = i === n - 1;
      submit.hidden = i !== n - 1;
      sum.hidden = true;
      if (i === n - 1) spec.renderSummary(form, val);
      if (focus) {
        var h = steps[i].querySelector('.fn-sh');
        if (h) h.focus({ preventScroll: true });
      }
    }

    next.addEventListener('click', function () {
      if (!started) { started = true; track(spec.startEvent); }
      if (validateStep(cur)) show(cur + 1, true);
    });
    back.addEventListener('click', function () { if (cur > 0) show(cur - 1, true); });
    form.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' && e.target.tagName !== 'TEXTAREA' && e.target.tagName !== 'BUTTON') {
        e.preventDefault();
        if (cur < steps.length - 1) next.click();
        else form.requestSubmit ? form.requestSubmit() : submit.click();
      }
    });
    form.addEventListener('change', function (e) {
      var f = fieldOf(e.target);
      if (f && f.classList.contains('invalid')) setInvalid(f, false);
    });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (sending) return;
      if (val('company_website')) return;
      for (var i = 0; i < steps.length; i++) {
        if (!validateStep(i)) { show(i, false); return; }
      }
      utmFill(form);
      var p = payload(form);
      var summary = spec.summary(val);
      sending = true;
      submit.disabled = true;
      submit.textContent = 'Sending…';
      fail.hidden = true;

      function finish(sent, detail) {
        form.hidden = true;
        done.hidden = false;
        var copy = done.querySelector('[data-done-copy]');
        var box = done.querySelector('[data-done-summary]');
        if (copy) copy.innerHTML = detail;
        if (box) box.innerHTML = summary.html;
        done.focus({ preventScroll: true });
        card.scrollIntoView({ block: 'start', behavior: 'smooth' });
        track(spec.completeEvent, { sent: sent ? 1 : 0 });
        sending = false;
        submit.disabled = false;
        submit.textContent = spec.submitLabel;
      }

      function fallback(reason) {
        var mail = mailto(spec.mailSubject, spec.mailBody(p, summary));
        finish(false, spec.fallbackCopy(mail, reason));
      }

      if (!endpoint) {
        fallback('preview');
        return;
      }
      postLead(endpoint, spec.toRemote(p)).then(function () {
        finish(true, spec.successCopy());
        if (typeof W.gtag === 'function') W.gtag('event', 'generate_lead', { form_id: form.id, method: 'spos' });
      }).catch(function () {
        fallback('network');
      });
    });

    utmFill(form);
    show(0, false);
  }

  function radioField(form, name) {
    var input = form.querySelector('[name="' + name + '"]');
    return input ? input.closest('.field') : null;
  }
  function inputField(form, name) {
    var input = form.elements[name];
    return input ? input.closest('.field') : null;
  }

  /* ---------- owner audit ---------- */
  var MARKET = { frisco: 'Frisco / North Texas', gf: 'Grand Forks / North Dakota' };
  var PTYPE = { sfr: 'Single-family', mf: 'Multifamily', comm: 'Small commercial' };
  var DOORS = { '1': '1 door', '2-4': '2–4 doors', '5-19': '5–19 doors', '20+': '20+ doors' };
  var SIT = { self: 'Self-managing', switch: 'Switching PM', vacant: 'Leasing a vacancy', buying: 'Buying' };
  var GOAL = { noi: 'Raise NOI and cash flow', lease: 'Fill vacancies faster', hands: 'Hands-off operations' };

  function auditSummary(val) {
    var market = val('market'), ptype = val('ptype'), doors = val('doors');
    var sit = val('situation'), goal = val('goal');
    var office = market === 'gf'
      ? 'Grand Forks office · (701) 356-9909'
      : 'Frisco office · (469) 224-4515';
    var approach = 'Full-service management conversation: leasing, rent collection, maintenance coordination, and owner reporting.';
    if (ptype === 'comm') approach = 'Small-commercial management conversation: occupancy, CAM or NNN recovery where the lease supports it, vendor coordination, and owner reporting.';
    if (ptype === 'mf' && (doors === '5-19' || doors === '20+')) approach = 'Multifamily operations conversation: unit turns, leasing pace, collections, and a single owner report across the doors.';
    if (sit === 'buying') approach = 'Acquisition support first: rent range and operating plan before close, then management from day one if you keep the asset.';
    if (sit === 'switch') approach = 'Transition plan: collect leases, deposits, keys, and vendor contacts, then run leasing and reporting without you chasing the handoff.';
    var focus = 'Keep the rent roll current and the owner report readable.';
    if (goal === 'lease' || sit === 'vacant') focus = 'Leasing and vacancy come first: price from local comps, list the unit, screen applicants, and shorten the empty stretch.';
    if (goal === 'noi') focus = 'Cash-flow focus: collections, controllable expenses, and fewer surprise turns. No fee is quoted on this screen.';
    if (goal === 'hands') focus = 'Hands-off focus: one local team for tenant calls, maintenance routing, and the monthly owner statement.';
    var next = 'Send the summary and a Plex team member typically replies within one business day. ' + office + '.';
    var html = '<div class="fn-kpis"><div class="fn-kpi"><span>Approach</span><b>' + approach.split(':')[0] + '</b></div>'
      + '<div class="fn-kpi"><span>Focus</span><b>' + (GOAL[goal] || 'Owner plan') + '</b></div>'
      + '<div class="fn-kpi"><span>Office</span><b>' + (market === 'gf' ? 'Grand Forks' : 'Frisco') + '</b></div></div>'
      + '<dl class="fn-recap">'
      + '<div><dt>Market</dt><dd>' + (MARKET[market] || '') + '</dd></div>'
      + '<div><dt>Property</dt><dd>' + (PTYPE[ptype] || '') + ' · ' + (DOORS[doors] || '') + '</dd></div>'
      + '<div><dt>Situation</dt><dd>' + (SIT[sit] || '') + '</dd></div>'
      + '<div><dt>Approach</dt><dd>' + approach + '</dd></div>'
      + '<div><dt>Focus</dt><dd>' + focus + '</dd></div>'
      + '<div><dt>Next step</dt><dd>' + next + '</dd></div></dl>';
    return { html: html, approach: approach, focus: focus, next: next, office: office };
  }

  function auditValidate(i, val, form) {
    if (i === 0) return [{ ok: !!val('market'), field: radioField(form, 'market'), focus: form.querySelector('[name=market]') }];
    if (i === 1) return [{ ok: !!val('ptype'), field: radioField(form, 'ptype'), focus: form.querySelector('[name=ptype]') }];
    if (i === 2) return [{ ok: !!val('doors'), field: radioField(form, 'doors'), focus: form.querySelector('[name=doors]') }];
    if (i === 3) return [{ ok: !!val('situation'), field: radioField(form, 'situation'), focus: form.querySelector('[name=situation]') }];
    if (i === 4) return [{ ok: !!val('goal'), field: radioField(form, 'goal'), focus: form.querySelector('[name=goal]') }];
    var phone = digits(val('phone'));
    var zip = digits(val('zip'));
    var rent = parseInt(digits(val('rent')), 10);
    return [
      { ok: !!val('name'), field: inputField(form, 'name'), focus: form.elements.name },
      { ok: EMAIL_RE.test(val('email')), field: inputField(form, 'email'), focus: form.elements.email },
      { ok: phone.length >= 10, field: inputField(form, 'phone'), focus: form.elements.phone },
      { ok: !!val('address'), field: inputField(form, 'address'), focus: form.elements.address },
      { ok: !val('zip') || zip.length === 5, field: inputField(form, 'zip'), focus: form.elements.zip },
      { ok: (rent > 0 && rent <= 2000000) || !!val('rent_band'), field: val('rent') ? inputField(form, 'rent') : radioField(form, 'rent_band'), focus: form.elements.rent },
      { ok: !!val('owner_location'), field: radioField(form, 'owner_location'), focus: form.querySelector('[name=owner_location]') },
      { ok: !!(form.elements.consent && form.elements.consent.checked), field: form.elements.consent && form.elements.consent.closest('.field'), focus: form.elements.consent }
    ];
  }

  function auditManagement(situation) {
    if (situation === 'switch') return 'other_pm';
    if (situation === 'buying') return 'buying';
    return 'self';
  }
  function auditPain(situation, goal) {
    if (situation === 'vacant' || goal === 'lease') return 'vacancy';
    if (goal === 'hands') return 'communication';
    return 'maintenance';
  }
  function mapAuditRemote(p) {
    var rent = parseInt(digits(p.rent), 10);
    var body = {
      market: p.market,
      doors: p.doors,
      management: auditManagement(p.situation),
      pain: auditPain(p.situation, p.goal),
      owner_location: p.owner_location,
      rent: rent > 0 ? String(rent) : '',
      rent_band: rent > 0 ? '' : (p.rent_band || ''),
      name: p.name,
      email: p.email,
      phone: p.phone,
      street: p.address,
      zip: p.zip || '',
      consent: p.consent ? 'true' : '',
      website: p.company_website || '',
      ptype: p.ptype,
      situation: p.situation,
      goal: p.goal,
      src_market: p.market,
      src_address: p.address
    };
    var t = tracking(p);
    for (var k in t) body[k] = t[k];
    return body;
  }

  /* ---------- GTB calculator (same published assumptions as SPOS) ---------- */
  var BAND = { u200: 175000, '200-350': 275000, '350-500': 425000, '500+': 550000 };
  var REPAIR = { ready: 0, cosmetic: 0.05, major: 0.15, inherited: 0.15 };
  function gtbMath(val) {
    var typed = parseInt(digits(val('retail')), 10);
    var retail = typed >= 10000 ? typed : (BAND[val('retail_band')] || 0);
    var repair = REPAIR[val('condition')] || 0;
    var commission = Math.round(retail * 0.06 / 100) * 100;
    var closing = Math.round(retail * 0.02 / 100) * 100;
    var repairs = Math.round(retail * repair / 100) * 100;
    var holding = Math.round(retail * 0.015 / 100) * 100;
    var costs = commission + closing + repairs + holding;
    var listing = retail - costs;
    var cashLow = Math.floor(Math.max(0, retail * (0.65 - repair)) / 1000) * 1000;
    var cashHigh = Math.floor(Math.max(0, retail * (0.78 - repair)) / 1000) * 1000;
    return { retail: retail, commission: commission, closing: closing, repairs: repairs, holding: holding, costs: costs, listing: listing, cashLow: cashLow, cashHigh: cashHigh };
  }
  function gtbSummary(val) {
    var m = gtbMath(val);
    var html = '<div class="fn-kpis"><div class="fn-kpi"><span>Fixed-up value</span><b>' + money(m.retail) + '</b></div>'
      + '<div class="fn-kpi"><span>Listing net (est.)</span><b>' + money(m.listing) + '</b></div>'
      + '<div class="fn-kpi"><span>As-is cash range</span><b>' + money(m.cashLow) + ' – ' + money(m.cashHigh) + '</b></div></div>'
      + '<dl class="fn-recap">'
      + '<div><dt>Commissions</dt><dd>' + money(m.commission) + ' (~6%)</dd></div>'
      + '<div><dt>Closing costs</dt><dd>' + money(m.closing) + ' (~2%)</dd></div>'
      + '<div><dt>Repairs</dt><dd>' + money(m.repairs) + '</dd></div>'
      + '<div><dt>Holding</dt><dd>' + money(m.holding) + ' (~1.5%, 3–4 months)</dd></div>'
      + '<div><dt>Cash path</dt><dd>No commissions, seller-paid repairs, or holding months in this estimate. Close window used here: 14–30 days.</dd></div></dl>';
    return { html: html, math: m };
  }
  function gtbValidate(i, val, form) {
    if (i === 0) {
      return [
        { ok: !!val('street'), field: inputField(form, 'street'), focus: form.elements.street },
        { ok: digits(val('zip')).length >= 5, field: inputField(form, 'zip'), focus: form.elements.zip },
        { ok: !!val('market'), field: inputField(form, 'market'), focus: form.elements.market }
      ];
    }
    if (i === 1) {
      var typed = parseInt(digits(val('retail')), 10);
      return [{ ok: !!val('retail_band') || typed >= 10000, field: inputField(form, 'retail'), focus: form.elements.retail }];
    }
    if (i === 2) return [{ ok: !!val('condition'), field: radioField(form, 'condition'), focus: form.querySelector('[name=condition]') }];
    if (i === 3) return [{ ok: !!val('timeline'), field: radioField(form, 'timeline'), focus: form.querySelector('[name=timeline]') }];
    if (i === 4) return [{ ok: !!val('mortgage'), field: radioField(form, 'mortgage'), focus: form.querySelector('[name=mortgage]') }];
    var phone = digits(val('phone'));
    return [
      { ok: !!val('name'), field: inputField(form, 'name'), focus: form.elements.name },
      { ok: phone.length >= 10, field: inputField(form, 'phone'), focus: form.elements.phone },
      { ok: EMAIL_RE.test(val('email')), field: inputField(form, 'email'), focus: form.elements.email },
      { ok: !!(form.elements.consent && form.elements.consent.checked), field: form.elements.consent && form.elements.consent.closest('.field'), focus: form.elements.consent }
    ];
  }

  $$('[data-funnel="audit"]').forEach(function (card) {
    bindFunnel(card, {
      endpointKey: 'plexAuditEndpoint',
      startEvent: 'plex_audit_start',
      completeEvent: 'plex_audit_complete',
      submitLabel: 'Send my audit',
      mailSubject: 'Plex owner audit',
      validate: auditValidate,
      renderSummary: function (form, val) {
        var box = form.querySelector('[data-summary]');
        if (box) box.innerHTML = auditSummary(val).html;
      },
      summary: auditSummary,
      toRemote: mapAuditRemote,
      successCopy: function () { return 'Your answers were sent to the Plex intake. A team member typically replies within one business day.'; },
      fallbackCopy: function (mail) {
        return 'Your summary is ready on this page. The live intake did not accept this request, so nothing was filed automatically. <a href="' + mail + '">Email this audit to Plex</a> or call <a href="tel:+18889099718">(888) 909-9718</a>.';
      },
      mailBody: function (p, s) {
        return ['Owner audit from plexcompanies.com', '',
          'Name: ' + p.name, 'Email: ' + p.email, 'Phone: ' + p.phone, 'Address: ' + p.address,
          'Market: ' + (MARKET[p.market] || p.market), 'Property: ' + (PTYPE[p.ptype] || p.ptype),
          'Doors: ' + (DOORS[p.doors] || p.doors), 'Situation: ' + (SIT[p.situation] || p.situation),
          'Goal: ' + (GOAL[p.goal] || p.goal), '', s.approach, s.focus, s.next,
          'UTM: ' + [p.utm_source, p.utm_medium, p.utm_campaign].filter(Boolean).join(' / ')].join('\n');
      }
    });
  });

  $$('[data-funnel="gtb"]').forEach(function (card) {
    bindFunnel(card, {
      endpointKey: 'gtbCalculatorEndpoint',
      startEvent: 'gtb_calculator_start',
      completeEvent: 'gtb_calculator_complete',
      submitLabel: 'Send my estimate',
      mailSubject: 'GuysThatBuy net-proceeds estimate',
      validate: gtbValidate,
      renderSummary: function (form, val) {
        var box = form.querySelector('[data-summary]');
        if (box) box.innerHTML = gtbSummary(val).html;
      },
      summary: gtbSummary,
      toRemote: function (p) {
        var body = {
          street: p.street, zip: p.zip, retail: p.retail, retail_band: p.retail_band,
          condition: p.condition, timeline: p.timeline, mortgage: p.mortgage,
          name: p.name, email: p.email, phone: p.phone, consent: p.consent ? 'true' : '',
          website: p.company_website || '', market: p.market
        };
        var t = tracking(p);
        for (var k in t) body[k] = t[k];
        return body;
      },
      successCopy: function () { return 'Your estimate request was sent. A team member typically replies within one business day. The figures on this page remain estimates, not an offer.'; },
      fallbackCopy: function (mail) {
        return 'Your estimate is on this page. The live calculator did not accept this request, so nothing was filed automatically. <a href="' + mail + '">Email this estimate to Plex</a> or call Guys That Buy at <a href="tel:+17017120602">(701) 712-0602</a>.';
      },
      mailBody: function (p, s) {
        var m = s.math || {};
        return ['GTB calculator from plexcompanies.com', '',
          'Name: ' + p.name, 'Email: ' + p.email, 'Phone: ' + p.phone,
          'Property: ' + p.street + ' ' + p.zip, 'Market: ' + p.market,
          'Fixed-up value: ' + money(m.retail), 'Listing net est.: ' + money(m.listing),
          'Cash range: ' + money(m.cashLow) + ' - ' + money(m.cashHigh),
          'Condition: ' + p.condition, 'Timeline: ' + p.timeline, 'Mortgage: ' + p.mortgage,
          'UTM: ' + [p.utm_source, p.utm_medium, p.utm_campaign].filter(Boolean).join(' / ')].join('\n');
      }
    });
  });

  /* ---------- Sell · Lease · Hold ---------- */
  var slh = $('[data-slh]');
  if (slh) {
    var out = $('[data-slh-out]');
    var copy = {
      sell: {
        k: 'Sell', h: 'Start with net proceeds, then compare every path.',
        p: 'Use the calculator for an illustrative listing-versus-cash read, then request the 3-Option Review if you want retail, cash, and hold on one page.',
        cta: '<a class="btn dark" href="/gtb-calculator/">Open the calculator</a><a class="btn outline" href="#intake">Get a 3-Option Review</a>'
      },
      lease: {
        k: 'Lease', h: 'Fill the vacancy, then keep the asset.',
        p: 'The owner audit captures market, doors, and leasing goal. Property Management handles the lease-up conversation from there.',
        cta: '<a class="btn dark" href="/plex-audit/">Start the owner audit</a><a class="btn outline" href="/property-management/">Property Management overview</a>'
      },
      hold: {
        k: 'Hold', h: 'Keep the property. Hand off the work.',
        p: 'The owner audit frames the operating plan. The 3-Option Review can still put a hold projection next to sell and cash.',
        cta: '<a class="btn dark" href="/plex-audit/">Start the owner audit</a><a class="btn outline" href="#studio">Run the hold numbers</a>'
      }
    };
    $$('[data-path]', slh).forEach(function (btn) {
      btn.addEventListener('click', function () {
        $$('[data-path]', slh).forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
        var c = copy[btn.getAttribute('data-path')];
        out.hidden = false;
        out.querySelector('[data-slh-k]').textContent = c.k;
        out.querySelector('[data-slh-h]').textContent = c.h;
        out.querySelector('[data-slh-p]').textContent = c.p;
        out.querySelector('[data-slh-cta]').innerHTML = c.cta;
        var goal = formGoal(btn.getAttribute('data-path'));
        if (goal) goal.value = btn.getAttribute('data-path');
        track('sell_lease_hold_pick', { path: btn.getAttribute('data-path') });
      });
    });
    bindSlhInquiry();
  }

  function formGoal(path) {
    var form = $('#slh-inquiry');
    return form && form.elements.goal ? form.elements.goal : null;
  }

  function bindSlhInquiry() {
    var form = $('#slh-inquiry');
    if (!form) return;
    var status = form.querySelector('[data-slh-status]');
    var sum = form.querySelector('[data-sum]');
    var endpoint = (CFG.plexRealEstateEndpoint || '').trim();
    utmFill(form);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.elements.company_website && form.elements.company_website.value) return;
      utmFill(form);
      var p = payload(form);
      var checks = [
        [!!p.goal, form.closest('[data-slh-out]')],
        [!!p.market, form.elements.market.closest('.field')],
        [!!p.street, form.elements.street.closest('.field')],
        [!p.zip || digits(p.zip).length === 5, form.elements.zip.closest('.field')],
        [!!p.timeline, form.elements.timeline.closest('.field')],
        [!!p.occupancy, form.elements.occupancy.closest('.field')],
        [!!p.condition, form.elements.condition.closest('.field')],
        [!!p.name, form.elements.name.closest('.field')],
        [EMAIL_RE.test(p.email), form.elements.email.closest('.field')],
        [digits(p.phone).length >= 10, form.elements.phone.closest('.field')],
        [!!p.consent, form.elements.consent.closest('.field')]
      ];
      var bad = false;
      checks.forEach(function (item) {
        if (item[1] && item[1].classList) item[1].classList.toggle('invalid', !item[0]);
        if (!item[0]) bad = true;
      });
      if (bad) {
        if (sum) { sum.hidden = false; sum.textContent = 'Please finish the highlighted answers before sending.'; }
        return;
      }
      if (sum) sum.hidden = true;
      var body = {
        mode: 'quiz', goal: p.goal, market: p.market, street: p.street, zip: p.zip || '',
        timeline: p.timeline, occupancy: p.occupancy, condition: p.condition,
        name: p.name, email: p.email, phone: p.phone, consent: p.consent ? 'true' : '',
        website: p.company_website || ''
      };
      var t = tracking(p);
      for (var k in t) body[k] = t[k];
      var mail = mailto('Sell Lease Hold inquiry', [
        'Sell · Lease · Hold from plexcompanies.com', '',
        'Path: ' + p.goal, 'Name: ' + p.name, 'Email: ' + p.email, 'Phone: ' + p.phone,
        'Property: ' + p.street + ' ' + (p.zip || ''), 'Market: ' + p.market,
        'Timeline: ' + p.timeline, 'Occupancy: ' + p.occupancy, 'Condition: ' + p.condition,
        'UTM: ' + [p.utm_source, p.utm_medium, p.utm_campaign].filter(Boolean).join(' / ')
      ].join('\n'));
      function show(msg) {
        if (!status) return;
        status.hidden = false;
        status.innerHTML = msg;
      }
      if (!endpoint) {
        show('This inquiry stayed on the page. <a href="' + mail + '">Email it to Plex</a> or call <a href="tel:+18889099718">(888) 909-9718</a>.');
        return;
      }
      var btn = form.querySelector('[type="submit"]');
      var label = btn ? btn.innerHTML : '';
      if (btn) { btn.disabled = true; btn.textContent = 'Sending…'; }
      postLead(endpoint, body).then(function () {
        show('Your inquiry was sent to Plex Real Estate. A team member typically replies within one business day.');
        track('sell_lease_hold_complete', { sent: 1, path: p.goal });
        if (typeof W.gtag === 'function') W.gtag('event', 'generate_lead', { form_id: form.id, method: 'spos' });
      }).catch(function () {
        show('The live intake did not accept this request, so nothing was filed automatically. <a href="' + mail + '">Email this inquiry to Plex</a> or call <a href="tel:+18889099718">(888) 909-9718</a>.');
        track('sell_lease_hold_complete', { sent: 0, path: p.goal });
      }).then(function () {
        if (btn) { btn.disabled = false; btn.innerHTML = label; }
      });
    });
  }
})();
