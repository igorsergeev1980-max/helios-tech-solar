/* ГЕЛІОС ТЕХ — інтерактив сайту */
(function () {
  'use strict';

  /* --- Header: фон при скролі --- */
  const header = document.querySelector('.site-header');
  const onScroll = () => {
    if (!header) return;
    header.classList.toggle('scrolled', window.scrollY > 40);
  };
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* --- Мобільне меню --- */
  const toggle = document.querySelector('.nav-toggle');
  const nav = document.querySelector('.nav');
  let backdrop = document.querySelector('.nav-backdrop');
  if (toggle && nav) {
    if (!backdrop) {
      backdrop = document.createElement('div');
      backdrop.className = 'nav-backdrop';
      document.body.appendChild(backdrop);
    }
    const close = () => {
      nav.classList.remove('open');
      backdrop.classList.remove('open');
      header.classList.remove('menu-open');
      document.body.style.overflow = '';
    };
    toggle.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      backdrop.classList.toggle('open', open);
      header.classList.toggle('menu-open', open);
      document.body.style.overflow = open ? 'hidden' : '';
    });
    backdrop.addEventListener('click', close);
    nav.querySelectorAll('a').forEach((a) => a.addEventListener('click', close));
  }

  /* --- Reveal при появі --- */
  const reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && reveals.length) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            e.target.classList.add('in');
            io.unobserve(e.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: '0px 0px -8% 0px' }
    );
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add('in'));
  }

  /* --- Анімовані лічильники --- */
  const counters = document.querySelectorAll('[data-count]');
  const animate = (el) => {
    const target = parseFloat(el.dataset.count);
    const dur = 1400;
    const start = performance.now();
    const suffix = el.dataset.suffix || '';
    const step = (now) => {
      const p = Math.min((now - start) / dur, 1);
      const eased = 1 - Math.pow(1 - p, 3);
      el.textContent = Math.round(target * eased) + suffix;
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  if ('IntersectionObserver' in window && counters.length) {
    const io2 = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            animate(e.target);
            io2.unobserve(e.target);
          }
        });
      },
      { threshold: 0.5 }
    );
    counters.forEach((el) => io2.observe(el));
  }

  /* --- FAQ акордеон --- */
  document.querySelectorAll('.acc__q').forEach((q) => {
    q.addEventListener('click', () => {
      const item = q.closest('.acc__item');
      const ans = item.querySelector('.acc__a');
      const open = item.classList.toggle('open');
      ans.style.maxHeight = open ? ans.scrollHeight + 'px' : null;
    });
  });

  /* --- Lightbox для галереї --- */
  const items = document.querySelectorAll('[data-lightbox]');
  if (items.length) {
    const lb = document.createElement('div');
    lb.className = 'lightbox';
    lb.innerHTML = '<button class="lightbox__close" aria-label="Закрити">&times;</button><img alt="">';
    document.body.appendChild(lb);
    const img = lb.querySelector('img');
    const close = () => {
      lb.classList.remove('open');
      document.body.style.overflow = '';
    };
    items.forEach((it) => {
      it.addEventListener('click', () => {
        img.src = it.dataset.lightbox || it.querySelector('img').src;
        lb.classList.add('open');
        document.body.style.overflow = 'hidden';
      });
    });
    lb.addEventListener('click', (e) => {
      if (e.target === lb || e.target.classList.contains('lightbox__close')) close();
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') close();
    });
  }

  /* --- Форма заявки (демо: відкриває лист; підключіть бекенд/Telegram) --- */
  document.querySelectorAll('form[data-lead]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const data = new FormData(form);
      const name = (data.get('name') || '').toString().trim();
      const phone = (data.get('phone') || '').toString().trim();
      const note = (data.get('note') || '').toString().trim();
      const ok = form.querySelector('.form-success');
      if (!name || !phone) return;
      // TODO: підключити надсилання на бекенд або в Telegram-бот.
      const subj = encodeURIComponent('Заявка з сайту — ГЕЛІОС ТЕХ');
      const body = encodeURIComponent(`Ім'я: ${name}\nТелефон: ${phone}\n${note ? 'Деталі: ' + note : ''}`);
      window.location.href = `mailto:?subject=${subj}&body=${body}`;
      if (ok) {
        ok.hidden = false;
        form.reset();
      }
    });
  });

  /* --- Поточний рік у футері --- */
  document.querySelectorAll('[data-year]').forEach((el) => {
    el.textContent = new Date().getFullYear();
  });
})();

/* --- CMS: підстановка контактів із content/settings.json (керується з /admin) --- */
(function () {
  var O = {
    p1: '066 510 20 22', p1l: '+380665102022',
    p2: '099 894 64 65', p2l: '+380998946465',
    p3: '068 241 92 63', p3l: '+380682419263',
    m: '380665102022', addr: 'Полтава та Полтавська область'
  };
  fetch('/content/settings.json', { cache: 'no-store' })
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (c) {
      if (!c) return;
      // 1) текстові заміни (display-номери та регіон)
      var pairs = [];
      if (c.phone1 && c.phone1 !== O.p1) pairs.push([O.p1, c.phone1]);
      if (c.phone2 && c.phone2 !== O.p2) pairs.push([O.p2, c.phone2]);
      if (c.phone3 && c.phone3 !== O.p3) pairs.push([O.p3, c.phone3]);
      if (c.address && c.address !== O.addr) pairs.push([O.addr, c.address]);
      if (pairs.length) {
        var w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
        var nodes = [], n;
        while ((n = w.nextNode())) nodes.push(n);
        nodes.forEach(function (node) {
          var t = node.nodeValue, before = t;
          pairs.forEach(function (p) { if (t.indexOf(p[0]) > -1) t = t.split(p[0]).join(p[1]); });
          if (t !== before) node.nodeValue = t;
        });
      }
      // 2) посилання: tel: та месенджери
      document.querySelectorAll('a[href]').forEach(function (a) {
        var h = a.getAttribute('href');
        if (c.phone1_link) h = h.replace('tel:' + O.p1l, 'tel:' + c.phone1_link);
        if (c.phone2_link) h = h.replace('tel:' + O.p2l, 'tel:' + c.phone2_link);
        if (c.phone3_link) h = h.replace('tel:' + O.p3l, 'tel:' + c.phone3_link);
        if (c.messenger && c.messenger !== O.m) {
          h = h.replace('%2B' + O.m, '%2B' + c.messenger)   // Viber
               .replace('t.me/+' + O.m, 't.me/+' + c.messenger) // Telegram
               .replace('wa.me/' + O.m, 'wa.me/' + c.messenger); // WhatsApp
        }
        a.setAttribute('href', h);
      });
    })
    .catch(function () {});
})();
