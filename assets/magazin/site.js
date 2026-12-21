(() => {
  const one = (selector, root = document) => root.querySelector(selector);
  const el = (type, text, cls) => {
    const node = document.createElement(type);
    node.textContent = text;
    if (cls) node.className = cls;
    return node;
  };
  const path = location.pathname.replace(/\.html$/, '');
  const toggle = one('.nav-toggle');
  const menu = one('#menu');
  const expand = show => {
    toggle.setAttribute('aria-expanded', String(show));
    toggle.setAttribute('aria-label', show ? 'Menü schließen' : 'Menü');
  };
  toggle.hidden = false;
  toggle.onclick = () => expand(toggle.getAttribute('aria-expanded') !== 'true');
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
      expand(false);
      toggle.focus();
    }
  });
  document.addEventListener('click', e => {
    if (!e.target.closest('.nav-toggle')) expand(false);
  });
  for (const a of menu.querySelectorAll('a')) {
    if (a.pathname === path) a.setAttribute('aria-current', 'page');
  }


  // Keep the existing choice handlers, preferences and disclosure together.
  const panel = one('#kfb-consent');
  if (panel && one('fieldset', panel)) {
    const fields = one('fieldset',panel);
    const details = el('details','');
    const intro = el('div','','privacy-intro');
    const actions = one('.kfb-consent-actions', panel);
    const [description, links, note] = panel.querySelectorAll(':scope > p');
    intro.append(one('h2',panel),description,links);
    panel.prepend(intro);
    note.remove();
    fields.before(details);
    details.append(el('summary','Einstellungen und Details'), fields);
    const save = one('[data-consent="save"]',panel);
    details.append(save);
    panel.append(actions);
    one('[data-consent="all"]', panel).textContent = 'Alle akzeptieren';
    details.addEventListener('toggle', () => { if (details.open) details.scrollIntoView({block:'nearest'}); });
    if (fields.textContent.includes('Google Analytics 4')) {
      description.textContent = 'Mit deiner Zustimmung nutzen wir Google Analytics für Statistiken. Deine Auswahl kannst du jederzeit im Footer ändern.';
    }
    document.querySelectorAll('[data-kfb-consent-open]').forEach(button => {
      button.addEventListener('click', () => { details.open = true; });
    });
  }

  const article = one('article .art-head');
  if (article && !one('.story-tools', article)) {
    const bar = el('div','','story-tools');
    for (const [action, label] of [['save','Merken'],['voice','Anhören']]) {
      const button = el('button','');
      button.dataset[action] = path;
      if (action === 'save') button.append(one('.utilities a[href="/merkliste"] svg').cloneNode(true));
      button.append(el('span', label));
      bar.append(button);
    }
    const message = el('small','');
    message.setAttribute('role','status');
    bar.append(message);
    article.append(bar);
  }
  const key = 'kfb-leseliste-1';
  const shelf = one('#saved');
  const read = () => {
    try {
      const items = JSON.parse(localStorage.getItem(key) || '[]');
      return items.filter(it => /^\/[a-z0-9/-]+$/.test(it.url) && typeof it.title === 'string');
    } catch { return []; }
  };
  function render() {
    const items = read();
    one('.utilities a[href="/merkliste"]').classList.toggle('full', !!items.length);
    document.querySelectorAll('[data-save]').forEach(button => {
      const active = items.some(item => item.url === button.dataset.save);
      button.hidden = false;
      button.setAttribute('aria-pressed',String(active));
      one('span',button).textContent = active ? 'Gemerkt' : 'Merken';
    });
    if (!shelf) return;
    shelf.replaceChildren();
    if (!items.length) {
      const link = el('a','Im Magazin stöbern','reading');
      link.href = '/';
      shelf.append(el('p','Noch keine Beiträge. Mit „Merken“ legst du Artikel hier ab.'),link);
    }
    for (const item of items) {
      const row = el('div','');
      const link = el('a',item.title,'reading');
      link.href = item.url;
      const remove = el('button','Entfernen','remove');
      remove.dataset.remove = item.url;
      remove.setAttribute('aria-label',item.title + ' entfernen');
      row.append(link,remove);
      shelf.append(row);
    }
  }
  render();
  window.addEventListener('storage', render);
  document.addEventListener('click', event => {
    const button = event.target.closest('[data-save],[data-remove]');
    if (!button) return;
    const url = button.dataset.save || button.dataset.remove;
    const items = read().filter(item => item.url !== url);
    if (button.dataset.save && button.getAttribute('aria-pressed') !== 'true') {
      items.unshift({url, title:one('main h1').textContent.trim()});
    }
    try {
      localStorage.setItem(key,JSON.stringify(items));
      render();
      if (shelf) one('a',shelf)?.focus();
    } catch {
      (shelf || one('small',button.parentElement)).textContent = 'Speichern ist in diesem Browser gesperrt.';
    }
  });

  // Read only the editorial copy, never the navigation or related links.
  const voice = one('[data-voice]');
  if (!voice || !window.speechSynthesis || !window.SpeechSynthesisUtterance) return;
  const synth = window.speechSynthesis;
  const status = one('small',voice.parentElement);
  const label = one('span',voice);
  let generation = 0;
  function stop(message = '') {
    generation++;
    synth.cancel();
    label.textContent = 'Anhören';
    status.textContent = message;
  }
  voice.hidden = false;
  voice.onclick = async () => {
    if (label.textContent !== 'Anhören') return stop();
    const id = ++generation;
    label.textContent = 'Stoppen';
    status.textContent = '';
    try {
      let doc = document;
      if (voice.dataset.voice !== path) {
        const response = await fetch(voice.dataset.voice);
        if (!response.ok) throw Error();
        doc = new DOMParser().parseFromString(await response.text(),'text/html');
      }
      const blocks = doc.querySelectorAll('main h1,.opener p,.prose p:not(.reference),.prose h2[id^=teil],.deck,.body > p,.body > h2,.body > ul > li,.body .story-grid p,.body .process li,.body .stat,.body .pull blockquote,.body .story-media figcaption');
      const queue = [...blocks].flatMap(b => {
        const copy = b.cloneNode(true);
        copy.querySelectorAll('.source-pill').forEach(el => el.remove());
        return copy.textContent.trim().match(/[^.!?]+[.!?]+\s*|[^.!?]+$/g) || [];
      });
      function next() {
        if (generation !== id) return;
        if (!queue.length) return stop();
        const speech = new SpeechSynthesisUtterance(queue.shift());
        speech.lang = 'de-DE';
        speech.onend = next;
        speech.onerror = () => { if (generation === id) stop('Keine Sprachausgabe verfügbar.'); };
        synth.speak(speech);
      }
      next();
    } catch { if (generation === id) stop('Beitrag nicht verfügbar.'); }
  };
  window.addEventListener('pagehide', () => { if (label.textContent === 'Stoppen') stop(); });
})();
