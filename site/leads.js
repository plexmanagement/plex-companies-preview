/* HubSpot Forms API v3. Success UI runs only after a 2xx response.
   Empty form GUIDs, network errors, and non-2xx responses leave the fields in place. */
(function (W) {
  'use strict';
  var STANDARD = { email: 1, firstname: 1, lastname: 1, phone: 1, message: 1, brand: 1, market: 1, page: 1,
    utm_source: 1, utm_medium: 1, utm_campaign: 1, utm_content: 1, utm_term: 1 };
  var SKIP_MESSAGE = { company_website: 1, consent: 1, form_id: 1, offer: 1, first_touch: 1, last_touch: 1,
    page_url: 1, referrer: 1, landing_page: 1, purl: 1, ref: 1, code: 1, hsa_ref: 1, gclid: 1, fbclid: 1, msclkid: 1, magnet: 1 };

  function cfg() { return W.PLEX_CONFIG || {}; }
  function hutk() {
    var m = document.cookie.match(/(?:^|;\s*)hubspotutk=([^;]*)/);
    return m ? decodeURIComponent(m[1]) : '';
  }
  function read(form) {
    var data = {};
    new FormData(form).forEach(function (v, k) {
      v = typeof v === 'string' ? v.trim() : v;
      if (data[k] === undefined) data[k] = v;
      else if (Array.isArray(data[k])) data[k].push(v);
      else data[k] = [data[k], v];
    });
    return data;
  }
  function text(v) { return Array.isArray(v) ? v.filter(Boolean).join('; ') : (v == null ? '' : String(v)); }
  function splitName(full) {
    var p = String(full || '').trim().split(/\s+/);
    if (!p[0]) return { firstname: '', lastname: '' };
    if (p.length === 1) return { firstname: p[0], lastname: '' };
    return { firstname: p[0], lastname: p.slice(1).join(' ') };
  }
  function slotFor(form) {
    var c = cfg();
    var id = form.getAttribute('data-slot') || (form.id && c.formSlots && c.formSlots[form.id]) || '';
    return id;
  }
  function showError(form) {
    var box = form.querySelector('.form-error');
    if (!box) {
      box = document.createElement('p');
      box.className = 'form-error';
      box.setAttribute('role', 'alert');
      form.appendChild(box);
    }
    box.hidden = false;
    box.innerHTML = 'We could not send this, so nothing was submitted. Your answers are still in the form. Call <a href="tel:+18889099718">(888) 909-9718</a> or email <a href="mailto:info@plexmanagement.com">info@plexmanagement.com</a>.';
    box.focus && box.setAttribute('tabindex', '-1');
    box.focus();
  }
  function buildFields(form, info) {
    var raw = read(form);
    var names = splitName(raw.contact_name || raw.fullname || '');
    var first = text(raw.firstname) || names.firstname;
    var last = text(raw.lastname) || names.lastname;
    var lines = [];
    Object.keys(raw).forEach(function (k) {
      if (STANDARD[k] || SKIP_MESSAGE[k]) return;
      var v = text(raw[k]);
      if (v) lines.push(k.replace(/_/g, ' ') + ': ' + v);
    });
    if (info && info.offer) lines.unshift('Request: ' + info.offer);
    if (info && info.tier) lines.push('Lead score: ' + info.score + ' (' + info.tier + ')');
    if (raw.landing_page) lines.push('Landing page: ' + text(raw.landing_page));
    if (raw.consent) lines.push('Call and text consent: yes');
    var fields = {
      email: text(raw.email),
      firstname: first,
      lastname: last,
      phone: text(raw.phone),
      message: lines.join('\n'),
      brand: text(raw.brand) || (info && info.brand) || '',
      market: text(raw.market),
      page: text(raw.page) || location.pathname,
      utm_source: text(raw.utm_source),
      utm_medium: text(raw.utm_medium),
      utm_campaign: text(raw.utm_campaign),
      utm_content: text(raw.utm_content),
      utm_term: text(raw.utm_term)
    };
    return fields;
  }
  function submit(form, info) {
    info = info || {};
    var hp = form.querySelector('[name="company_website"]');
    if (hp && hp.value) return Promise.resolve({ ignored: true });
    var c = cfg();
    var slot = info.slot || slotFor(form);
    var guid = c.hubspotFormGuids && c.hubspotFormGuids[slot];
    var portal = c.hubspotPortalId;
    if (!portal || !guid) return Promise.reject(new Error('not-configured'));
    var fields = buildFields(form, info);
    var payloadFields = Object.keys(fields).filter(function (k) { return fields[k] !== ''; }).map(function (k) {
      return { name: k, value: String(fields[k]).slice(0, 65000) };
    });
    var context = { pageUri: location.href.split('#')[0], pageName: document.title };
    var cookie = hutk();
    if (cookie) context.hutk = cookie;
    return fetch('https://api.hsforms.com/submissions/v3/integration/submit/' + portal + '/' + guid, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ fields: payloadFields, context: context })
    }).then(function (r) {
      if (!r.ok) throw new Error('hubspot-' + r.status);
      if (typeof W.gtag === 'function') {
        W.gtag('event', 'generate_lead', { form_id: info.formId || form.id || slot, brand: fields.brand || '', method: 'hubspot' });
      }
      return r.json().catch(function () { return { ok: true }; });
    });
  }
  W.PlexLeads = { submit: submit, showError: showError, read: read };
})(window);
