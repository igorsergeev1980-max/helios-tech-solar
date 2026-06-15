# ГЕЛІОС ТЕХ — Бриф преміум-редизайну

Сонячні електростанції під ключ · Полтава та область. Чистий HTML/CSS/JS, без фреймворків.
Мета: підняти візуал до рівня преміум tech-бренду (темна основа + сонячний акцент), посилити довіру та конверсію, **не зламавши наявний JS і скелет шапки/футера**.

---

## 0. КРИТИЧНІ ОБМЕЖЕННЯ (не ламати)

Зберегти БЕЗ ЗМІН класи/атрибути/id (на них зав'язаний `main.js` + `calculator.js`):
- Шапка: `.site-header`, `.site-header.scrolled`, `.site-header.menu-open`, `.nav`, `.nav.open`, `.nav__links`, `.nav-toggle` (3×`<span>`), `.nav-backdrop` (створюється з JS).
- Reveal: `.reveal` + `.reveal.in` + `data-delay="1|2|3"`.
- Акордеон: `.acc`, `.acc__item`, `.acc__item.open`, `.acc__q` (button), `.acc__a` (max-height керує JS через `scrollHeight`).
- Галерея/лайтбокс: `.gallery__item[data-lightbox]`; динамічний `.lightbox`, `.lightbox.open`, `.lightbox__close`.
- Лічильники: `[data-count]` + `[data-suffix]`.
- Форма: `form[data-lead]` з полями `name`/`phone`/`note` + `.form-success[hidden]`.
- Рік: `[data-year]`. Плаваючі кнопки: `.floating`, `.pulse`.
- Калькулятор: `id="calc"`, `input name="consumption"` (range), `name="goal"`, `name="battery"` (radio); `#calc-result[hidden]`, `#r-power`, `#r-panels`, `#r-inverter`, `#r-battery`, `#r-battery-row`, `#cons-val`. Стилі `.calc-grid/.calc-card/.calc-result/.calc-row/.calc-opt` лишаються, візуал піднімаємо.
- Шляхи до фото в `assets/img/*` НЕ змінювати (файли вже існують). Скелет `<header>`/`<footer>` зберігаємо — тільки оформлення.

Правило змін: редизайн — це **переписування `styles.css` (токени + компоненти) + точкове ДОДАВАННЯ нової розмітки/класів**. Наявні класи не перейменовуємо; нові секції отримують нові класи з префіксами нижче.

---

## 1. ДИЗАЙН-ТОКЕНИ (точні значення → `:root` у `styles.css`)

Концепт: **dark-first преміум** (графіт near-black як база темних зон + білі «світлі» секції для читабельності лендингу) з **єдиним сонячним градієнтним акцентом** (amber→orange) і вторинним зеленим (еко/галочки). Збереження сумісності: старі імена `--ink/--navy/--sun/--sun-2/--green/--grad/--grad-dark` ЛИШАЄМО (на них спираються `-webkit-text-fill`, кнопки, стрілки), додаємо нові токени поряд.

### 1.1 Палітра
```css
:root{
  /* база темна (преміум) */
  --bg-0:#070B12;          /* near-black, найтемніший фон/футер */
  --bg-1:#0B1320;          /* темні секції */
  --bg-2:#101B2C;          /* картки на темному / elevated */
  --bg-3:#16243A;          /* борд/розділювач на темному */
  --navy:#091622;          /* (legacy, лишити) */

  /* світлі секції лендингу */
  --bg:#ffffff;
  --bg-soft:#F4F7FB;
  --bg-soft-2:#E9F0F8;
  --line:#E2E9F1;
  --line-2:#D2DDEA;

  /* текст */
  --ink:#0C1626;           /* заголовки на світлому */
  --ink-2:#1B2A3D;
  --muted:#5A6B80;         /* вторинний на світлому (контраст ≥4.6:1) */
  --on-dark-1:#F4F8FC;     /* текст на темному, primary  ~15:1 */
  --on-dark-2:#AEC0D4;     /* secondary на темному ~7:1 */
  --on-dark-3:#7C8FA6;     /* tertiary на темному ~4.6:1 */

  /* акценти */
  --sun:#FFB200;           /* основний сонячний (legacy лишити) */
  --sun-2:#FF7A1A;         /* захід (legacy лишити) */
  --sun-ink:#1A1206;       /* текст НА сонячній заливці (контраст) */
  --green:#16A36A; --green-2:#0F8D5B;

  /* градієнти */
  --grad:linear-gradient(135deg,#FFB200 0%,#FF7A1A 100%);       /* CTA, акцент */
  --grad-dark:linear-gradient(165deg,#101B2C 0%,#070B12 100%);  /* темні секції */
  --grad-mesh:                                                  /* живий hero-фон поверх фото-оверлею */
     radial-gradient(60% 80% at 18% 22%,rgba(255,178,0,.18),transparent 60%),
     radial-gradient(55% 70% at 82% 30%,rgba(255,122,26,.16),transparent 60%);
  --grad-text:linear-gradient(120deg,#FFC542 0%,#FF7A1A 100%);  /* підсвічене слово в H1 */
}
```
Правило застосування: сонячний градієнт — ТІЛЬКИ на одному ключовому елементі секції (CTA / число KPI / іконка-чіп / лінія-акцент). Не заливати ним площини.

### 1.2 Типографіка (шрифти лишаються: Manrope display + Inter body)
Fluid-шкала на `clamp()`, modular ≈1.25. Display навмисно великий, tight tracking.
```css
:root{
  --ff:'Inter',system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;
  --ff-head:'Manrope',var(--ff);
  --fs-eyebrow:.82rem;
  --fs--1:clamp(.86rem,.83rem+.15vw,.95rem);
  --fs-0 :clamp(1rem,.96rem+.2vw,1.12rem);                 /* body */
  --fs-1 :clamp(1.18rem,1.05rem+.5vw,1.4rem);              /* lead */
  --fs-2 :clamp(1.45rem,1.2rem+1.1vw,2rem);                /* h3/мал. h2 */
  --fs-3 :clamp(1.8rem,1.4rem+1.9vw,2.7rem);               /* h2 */
  --fs-4 :clamp(2.4rem,1.7rem+3.2vw,4.2rem);               /* h1 inner */
  --fs-hero:clamp(2.7rem,1.8rem+4.6vw,5.2rem);             /* h1 home/display */
}
h1,h2,h3,h4{font-family:var(--ff-head);letter-spacing:-.025em;line-height:1.06}
h1{font-weight:800;line-height:1.0}
body{font-size:var(--fs-0);line-height:1.62;letter-spacing:-.005em}
.lead{font-size:var(--fs-1);line-height:1.55}
.eyebrow{font-size:var(--fs-eyebrow);letter-spacing:.16em;text-transform:uppercase;font-weight:700}
```
Деталь display: `.h-accent{background:var(--grad-text);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}` — обгортати 1 слово в заголовку (напр. «незалежними», «під ключ»). `text-wrap:balance` на h1/h2.

### 1.3 Простір / сітка / ритм
```css
:root{
  --container:1200px;
  --container-wide:1320px;
  --pad:clamp(20px,5vw,40px);
  --gap:clamp(18px,3vw,28px);
  --space-section:clamp(64px,8vw,120px);  /* padding-block секцій */
  --space-s:clamp(14px,2vw,22px);
  --space-m:clamp(22px,3vw,34px);
  --space-l:clamp(40px,6vw,72px);
}
.section{padding-block:var(--space-section)}
```
Сітка: 12-колонкова логіка зберігається через існуючі `.grid--2/3/4`, `.split`. Додати акцент асиметрії: для split — `grid-template-columns:1.15fr .85fr` (текст ширший за медіа в текстових блоках). Максимум контенту центрований; full-bleed медіа/градієнти — через секцію на всю ширину.

### 1.4 Радіуси / тіні / скло
```css
:root{
  --r-sm:14px; --r:20px; --r-lg:28px; --r-xl:34px; --r-pill:999px;
  /* м'які багатошарові тіні (світло зверху) */
  --shadow-sm:0 1px 2px rgba(8,14,24,.06),0 4px 12px -4px rgba(8,14,24,.10);
  --shadow:0 2px 6px rgba(8,14,24,.06),0 14px 34px -12px rgba(8,14,24,.16);
  --shadow-lg:0 8px 24px -8px rgba(8,14,24,.18),0 30px 70px -24px rgba(8,14,24,.30);
  --shadow-sun:0 10px 26px -6px rgba(255,122,26,.42);
  /* скло (для sticky-header на темному hero, чіп-карток) */
  --glass-bg:rgba(255,255,255,.07);
  --glass-bd:rgba(255,255,255,.14);
  --glass-blur:saturate(160%) blur(14px);
  /* inset highlight для «преміум» країв карток */
  --hairline:inset 0 1px 0 rgba(255,255,255,.55);
}
.card-premium{background:#fff;border:1px solid var(--line);border-radius:var(--r);
  box-shadow:var(--shadow),var(--hairline)}
.glass{background:var(--glass-bg);-webkit-backdrop-filter:var(--glass-blur);
  backdrop-filter:var(--glass-blur);border:1px solid var(--glass-bd)}
```
На темному тлі opacity скла тримати .05–.10 (не світліше). Тіні на темних секціях замінювати на `border:1px solid var(--bg-3)` + ледь помітне внутрішнє світло.

### 1.5 Рух (єдині токени анімацій)
```css
:root{ --ease:cubic-bezier(.22,1,.36,1); --ease-out:cubic-bezier(.16,1,.3,1);
  --dur-1:.18s; --dur-2:.32s; --dur-3:.6s; }
```
Усі hover/transition/reveal використовують ці значення (а не ad-hoc). `@media (prefers-reduced-motion:reduce)` вимикає трансформи й mesh-анімацію (вже частково є — розширити).

---

## 2. ФОТО-ТРІТМЕНТ (єдина візуальна мова знімків)

Файли НЕ чіпаємо — працюємо CSS-обгорткою. Створити утиліту-обгортку `.media` (застосувати до `.service__media`, `.split__media`, `.gallery__item`, hero/page-hero bg через спільні правила).

1. **Єдині пропорції:**
   - картки послуг/галерея: `aspect-ratio:4/3` (вже є), tall-варіант `.gallery__item--tall` → `3/4`.
   - split-медіа: `4/3`. Hero: full-bleed cover. Відео: `16/10` (вже є).
   - Усе зображення: `object-fit:cover`.
2. **`object-position`:** дахи/панелі — `object-position:50% 38%` (тримати горизонт/панелі у верх. третині); обладнання (інвертор/АКБ/щит) — `50% 50%`; команда за роботою — `50% 40%`. Задати через утиліти `.op-top{object-position:50% 32%}`, `.op-center`, `.op-low`.
3. **Градієнтний оверлей для читабельності тексту поверх фото** (hero/page-hero/gallery cap):
```css
/* діагональний бренд-оверлей для hero (під текст ліворуч-знизу) */
.hero__bg::after{background:
  linear-gradient(105deg,rgba(7,11,18,.86) 0%,rgba(7,11,18,.5) 42%,rgba(7,11,18,.18) 70%),
  linear-gradient(0deg,rgba(7,11,18,.9) 0%,transparent 46%)}
.page-hero__bg::after{background:linear-gradient(115deg,rgba(7,11,18,.92),rgba(7,11,18,.55))}
.gallery__cap{background:linear-gradient(transparent,rgba(7,11,18,.9))}
```
4. **Легка тонова корекція (єдиний «look»):** на галерейних/сервісних фото — стримана корекція, не дуотон (фото реальних об'єктів мають лишатись правдивими): `filter:contrast(1.04) saturate(1.05) brightness(1.01)`. На hover галереї прибирати фільтр + `scale(1.06)` (вже є scale). Дуотон НЕ застосовувати до доказових фото робіт.
5. **Корекція «завалених» горизонтів:** для конкретних знімків з нахилом — мікро-обертання в обгортці без обрізки змісту: утиліта `.deskew-r{transform:rotate(-.6deg) scale(1.03)}` / `.deskew-l{transform:rotate(.6deg) scale(1.03)}` на `<img>` всередині `overflow:hidden` контейнера (scale прибирає білі кути). Застосовувати точково там, де горизонт явно завалений (кандидати: `roof-beige-bluesky`, `roof-pink-house`). Зверніть увагу: у `assets/img/` вже є тека `_deskew` — узгодити, щоб не дублювати корекцію (якщо файл уже виправлений — CSS-нахил не додавати).
6. **Hero-фон преміум:** поверх фото додати живий mesh: `.hero__bg` отримує додатковий шар `--grad-mesh` (повільний дрейф 18s, off при reduced-motion) — створює відчуття «світла/енергії», не перекриваючи знімок.

---

## 3. ПОСЕКЦІЙНИЙ МАКЕТ КОЖНОЇ СТОРІНКИ

Легенда: **(є)** = вже існує, лишаємо й піднімаємо візуал; **(NEW)** = додати; порядок зверху вниз.

### 3.1 `index.html` (головна)
1. **Sticky header** (є) — скляний при скролі (`.scrolled`→`.glass`), на hero прозорий поверх темного оверлею.
2. **Hero** (є) — діагональний бренд-оверлей + mesh; H1 з підсвіченим словом (`.h-accent`); badge-pill (є); 2 CTA (є: primary + outline-light); `.trust-row` (є) 4 пункти. Додати під CTA мікро-доказ-рядок **(NEW)** `.hero__proof`: «★ Місцева команда • Полтава та область • Гарантія на роботи».
3. **Trust-band (NEW)** `.trustband` — одразу під hero, «нависає» (`margin-top:-44px`, `.glass`/світла картка з тінню): ряд — зліва рейтинг-блок (★ + «Працюємо в Полтаві та області»), праворуч бейджі: «Обладнання Deye», «Монтаж 1–3 дні», «Гарантія на обладнання та роботи», «Безкоштовний замір». Логотип/бейдж Deye як `.badge-chip`. (Тільки реальні твердження, без вигаданих цифр.)
4. **Stats** (є) `.stats` з `[data-count]` — лишаємо 4 показники; візуал: на темній підкладці `--bg-1`, числа — `--grad-text`. (НЕ міняти data-count/suffix.)
5. **Services** (є) `.grid--4` 4 картки `.service` + `.mini-grid` 4 mini (є). Підняти: верхня акцент-смужка на hover, іконка-чіп з градієнтом, стрілка-зсув.
6. **Why us** (є) `.grid--3` 6 `.feature`. Візуал: `.card-premium`, іконки в градієнт-чіпі.
7. **Equipment split (Deye)** (є) `.split` + lightbox.
8. **Process (NEW-візуалізація)** (є) `.steps--row` 5 кроків — додати горизонтальний конектор-лінію між кроками `.steps__line` (CSS, ховається на мобільному) для «візуалізації шляху».
9. **Економія/фінансування (NEW)** `.finance` — блок із 3 картками: «Окупність» (орієнтовно, без вигаданих чисел — формулювання «розраховуємо індивідуально»), «Оплата частинами / розстрочка» (якщо є домовленість — інакше «зручні способи оплати»), «Зелена енергія = менші рахунки». CTA на калькулятор. Розташувати між process і works.
   > Усі суми/відсотки залишити плейсхолдерами з підказкою-коментарем «замінити на реальні умови» — не вигадувати.
10. **Works gallery** (є) `.gallery` 6 шт + lightbox. Підняти cap-оверлей.
11. **Video** (є) `.split` + `<video>`.
12. **Calculator CTA band** (є) `.cta-band` — темна, з radial-glow.
13. **Соц-довіра — багатша (NEW + є):**
    - **Counters-доказ** (вже в Stats) — лишаємо.
    - **Testimonials** (є) `.grid--3` `.quote` зі `.stars`. Підняти: картка `.card-premium`, велика лапка, аватар-градієнт. Додати рядок-плейсхолдер для гео+конкретики («Полтава · приватний будинок · потужність ___ кВт») — структуру лишити, тексти позначити як редаговані (`note-edit` вже застосовується).
    - **Logos/бейджі (NEW)** `.partner-strip` — marquee-стрічка брендів обладнання (Deye + ін. реальні: JA Solar/Jinko/LONGi/Huawei — ставити лише ті, що дійсно ставите) з `mask` згладжуванням країв, пауза на hover.
14. **FAQ** (є) `.acc` 6 питань. Візуал: ліва акцент-смужка на `.acc__item.open`, плавна стрілка `+`→`×` (є).
15. **Final CTA + form** (є) `.split` + `form[data-lead]` (`name/phone/note` + `.form-success`).
16. **Mega-footer (NEW-розширення)** — див. 3.8.
17. **Floating** (є) + **Sticky-CTA bar (NEW)** — див. компонент 4.

### 3.2 `poslugy.html`
1. Header (є) · 2. Page-hero (є) з бренд-оверлеєм.
2. **Intro section__head** (є).
3. **3 split-рішення** (є): Гібридні / Мережеві / Станції з АКБ — `.split` + `.split--rev` чергування + chip-list + lightbox. Підняти медіа-тінь, eyebrow «Рішення 0X».
4. **Сервіс split** (є).
5. **Other services** (є) `.grid--4`.
6. **(NEW) Порівняльна таблиця типів станцій** `.compare` — `<table>` «Гібридна / Мережева / З АКБ» × рядки (Економія вдень / Світло при відключеннях / Резерв на ніч / Стартова вартість / Кому підходить) з ✓/✗-іконками (зелені/сірі). Знімає головне питання «що обрати». Ставити після 3 split-рішень.
7. **(NEW) Класи комплектації** `.tiers` — 3 картки Eco / Стандарт / Преміум (різні бренди панелей/інверторів); ціни/склад — плейсхолдери «уточнюйте» (не вигадувати $). Опційно, якщо клієнт надасть дані — інакше лишити як каркас з коментарем.
8. **CTA band** (є). 9. Footer (mega). 10. Floating + sticky-CTA.

### 3.3 `yak-pratsyuyemo.html`
1. Header · 2. Page-hero (є, фон команди).
2. **5 кроків** (є) `.steps` (колонка) — додати вертикальний конектор-лінію `.steps--vert` з нумерованими кружками-маркерами на лінії (візуалізація timeline).
3. **Split: безкоштовний замір** (є) + lightbox.
4. **Split-rev: якість монтажу** (є) + lightbox.
5. **Guarantee** (є) `.grid--3`.
6. **(NEW) Гарантії в цифрах** `.warranty-band` — окремий помітний блок-рядок: «Панелі — ресурс до 25 років», «Гарантія виробника на інвертор/АКБ Deye», «Гарантія на монтажні роботи», «Гарантійний супровід». (Цифри панелей коректні; для років інвертора — плейсхолдер під реальні умови.) Повторити меседж гарантії 2× на сторінці (тут + у CTA).
7. CTA band (є). 8. Footer. 9. Floating + sticky-CTA.

### 3.4 `roboty.html`
1. Header · 2. Page-hero (є).
2. **Roof & ground gallery** (є) `.gallery` + tall + lightbox.
3. **(NEW) Фільтр галереї** `.gallery-filter` — radio-кнопки «Усі / Дахи / Наземні / Обладнання» на чистому CSS (`:has(:checked)` ховає неактивні `.gallery__item`). Класи-теги на item (`data-cat="roof|ground|eq|team"`) — НЕ чіпати `data-lightbox`.
4. **Equipment in home** (є) `.gallery` + lightbox.
5. **Team at work** (є) `.gallery` + lightbox.
6. **(NEW) Картки-кейси** `.case-card` — структура під реальні об'єкти: фото + місто (Полтава/Кременчук/Миргород) + потужність кВт + тип станції + місяць монтажу. Текст-плейсхолдери, позначені редагованими; це найсильніший локальний доказ. Лайтбокс через `data-lightbox` зберігати.
7. Video (є). 8. CTA band (є). 9. Footer. 10. Floating + sticky-CTA.

### 3.5 `kalkulyator.html` — НЕ ламати id/name (див. §0)
1. Header · 2. Page-hero (є).
2. **Calc section** (є) `.calc-grid`: `#calc` (range `consumption` + `#cons-val`, radio `goal`, radio `battery`) → `#calc-result[hidden]` з `#r-power/#r-panels/#r-inverter/#r-battery/#r-battery-row`. Візуал: ліва картка `.card-premium`; права `.calc-result` на `--grad-dark` з radial-glow; число економії як `--grad-text`. **Логіку/розмітку id не чіпати**, тільки CSS.
   - **(NEW, опційно-візуально)** прогрес/кроки як декоративний `.quiz-bar` над формою (3 точки) — суто оформлення, без зміни submit-логіки.
3. **How it works** (є) `.grid--3`.
4. **(NEW) Блок економії-пояснення** `.calc-explain` — «Що далі після розрахунку» + повтор УТП «безкоштовний замір».
5. CTA band (є). 6. Footer. 7. Floating + sticky-CTA.

### 3.6 `pro-nas.html`
1. Header · 2. Page-hero (є).
2. **Who we are** (є).
3. **(NEW) Stats-довіра** `.stats` з `[data-count]` — «років на ринку», «об'єктів у Полтаві та області», «міст покриття» (реальні цифри від клієнта; інакше плейсхолдер). Локальні цифри сильніші за національні.
4. **Values** (є) `.grid` `.feature`.
5. **Team gallery** (є) `.gallery` + lightbox.
6. **(NEW) Геопокриття** `.coverage` — перелік міст (Полтава, Кременчук, Лубни, Миргород, Гадяч + радіус) + наявна OSM-мапа (як на kontakty). Покращує локальну довіру/SEO.
7. **(NEW) Бренди/сертифікати** `.partner-strip` (ті самі реальні логотипи).
8. CTA band (є). 9. Footer. 10. Floating + sticky-CTA.

### 3.7 `kontakty.html`
1. Header · 2. Page-hero (є).
2. **Contacts + form split** (є): ліворуч `.chip-list` контакти + месенджер-кнопки; праворуч `.form-card` `form[data-lead]` (`name/phone/note` + `.form-success`). Підняти: `:focus-within` рамка-акцент, плаваючі лейбли (CSS, без зміни id/name).
3. **Map** (є) OSM iframe.
4. **(NEW) SLA-смуга** `.sla-band` — «Передзвонимо протягом 15 хвилин», «Безкоштовний виїзд», «Виїзд по області» (узгоджено з наявним меседжем). Конкретні строки = довіра.
5. CTA band (є). 6. Footer. 7. Floating + sticky-CTA.

### 3.8 Mega-footer (NEW-розширення, усі сторінки) — скелет `.site-footer` зберегти
Лишити структуру `.footer-grid` (4 колонки: бренд+месенджери / Послуги / Меню / Контакти) + `.footer-bottom`. Додати ЗВЕРХУ футера CTA-блок `.footer-cta` (NEW), що «нависає» (`margin-bottom:-… / border-radius`, градієнт-фон): заголовок + кнопка «Безкоштовний розрахунок». Решта — оформлення: темніший фон `--bg-0`, hairline-роздільники `rgba(255,255,255,.08)`, бейджі Deye/сертифікатів у колонці бренду, тонкий hover на лінках (`--sun`). Контакти/телефони/гео — без змін тексту.

---

## 4. КОМПОНЕНТИ ТА ЇХ КЛАСИ

### 4.1 Наявні (лишаємо клас → оновлюємо стиль)
| Компонент | Класи (не перейменовувати) | Що робимо |
|---|---|---|
| Header | `.site-header(.scrolled/.menu-open)`, `.brand`, `.brand__mark/__name/__sub` | скляний scrolled, прозорий на hero |
| Nav | `.nav(.open)`, `.nav__links`, `.nav-toggle`, `.nav-backdrop`, `.header-phone` | без змін поведінки |
| Кнопки | `.btn`, `--primary/--ghost/--dark/--outline-light/--lg/--block` | новий тінь/hover-lift токени |
| Hero | `.hero`, `.hero__bg`, `.hero__inner`, `.hero__lead`, `.hero__cta`, `.badge`, `.trust-row` | оверлей+mesh, h-accent |
| Stats | `.stats`, `.stat`, `.stat__num`, `.stat__label` + `[data-count][data-suffix]` | темна підкладка, grad-text |
| Картки | `.service(__media/__tag/__body/__link)`, `.feature(__icon)`, `.mini` | card-premium, чіп-іконки |
| Steps | `.steps(--row)`, `.step`, `.step__n` | + конектор-лінія |
| Split | `.split(--rev)`, `.split__media`, `.chip-list` | тіні медіа, асиметрія |
| Gallery | `.gallery`, `.gallery__item(--tall)[data-lightbox]`, `.gallery__cap` | оверлей cap |
| Lightbox | `.lightbox(.open)`, `.lightbox__close` (з JS) | стиль не ламати |
| Quote | `.quote(__mark/__author/__avatar)`, `.stars` | card-premium |
| FAQ | `.acc`, `.acc__item(.open)`, `.acc__q`, `.acc__a` | ліва смужка |
| CTA band | `.cta-band(__btns)`, `.eyebrow` | radial-glow |
| Форма | `form[data-lead]`, `.field`, `.form-note`, `.form-card`, `.form-success[hidden]` | focus-within, floating label |
| Footer | `.site-footer`, `.footer-grid`, `.footer-brand`, `.footer-contacts`, `.foot-msgr`, `.footer-bottom`, `[data-year]` | + `.footer-cta` |
| Floating | `.floating`, `.f-call/.f-viber/.f-tg`, `.pulse` | без змін |
| Calc | `#calc`, `#calc-result`, `#r-*`, `#cons-val`, `.calc-grid/.calc-card/.calc-result/.calc-row/.calc-opt`, range/radio names | лише CSS |
| Page-hero | `.page-hero(__bg)`, `.crumbs` | бренд-оверлей |
| Reveal | `.reveal(.in)[data-delay]` | лишити; додати reduced-motion |

### 4.2 Нові класи (додаємо)
- `.trustband`, `.badge-chip`, `.hero__proof`
- `.finance`, `.finance__card`
- `.warranty-band`, `.warranty-band__item`
- `.partner-strip`, `.partner-strip__track` (marquee)
- `.compare` (table), `.compare__yes`/`.compare__no`
- `.tiers`, `.tier-card`, `.tier-card--featured`
- `.gallery-filter`, `[data-cat]` (на існуючих `.gallery__item`, поруч із `data-lightbox`)
- `.case-card`, `.case-card__meta`
- `.coverage`, `.coverage__list`
- `.sla-band`, `.sla-band__item`
- `.footer-cta`
- `.cta-bar` (sticky), `.cta-bar__close` (input-toggle CSS), `.steps__line`, `.quiz-bar`
- утиліти: `.h-accent`, `.card-premium`, `.glass`, `.media`, `.op-top/.op-center/.op-low`, `.deskew-r/.deskew-l`

> Нові інтерактиви робити **на чистому CSS** (`:has(:checked)`, `:target`, `<details>`-стиль) або додавати в `main.js` НОВІ обробники, не торкаючись існуючих. Sticky-CTA appearance — бажано `animation-timeline:scroll()` (CSS), fallback — простий `position:fixed`.

---

## 5. МІКРОАНІМАЦІЇ ТА ІНТЕРАКЦІЇ (єдині токени §1.5)

1. **Кнопки CTA:** `:hover{transform:translateY(-2px)}`, `:active{transform:translateY(0) scale(.98)}`, тінь `--shadow-sun`; на темному — фокус-кільце `outline:2px solid var(--sun);outline-offset:3px`.
2. **Reveal (є):** stagger через `data-delay` (лишити). На преміум — додати `.reveal` варіанти напрямку для split-медіа (легкий `translateX`), усе під reduced-motion.
3. **Картки (service/feature/quote/case):** hover-lift `translateY(-6px)` + посилення тіні `--shadow-lg`; на `.service` — верхня акцент-смужка `0→3px` градієнтом; стрілка `.service__link svg` зсув `translateX(4px)` (є).
4. **Лічильники (є):** `[data-count]` ease-out (вже в JS) — лишити; число у grad-text.
5. **Nav:** підкреслення-reveal знизу лінка (є, `::after` width 0→100%) — лишити, колір `--grad`.
6. **Header:** плавний перехід прозорий→скляний при `.scrolled` (`--dur-2`).
7. **Hero mesh:** повільний `@keyframes drift` 18s alternate (off при reduced-motion).
8. **Галерея:** `img scale(1.06)` + cap-оверлей slide-up (є); фокус/hover прибирає `filter`.
9. **FAQ:** `+`→`×` rotate 45° (є); ліва акцент-смужка fade-in на `.open`.
10. **Форма:** `:focus-within` рамка + м'яке кільце `0 0 0 4px rgba(255,178,0,.16)`; плаваючий лейбл через `:placeholder-shown` (CSS); inline-стан помилки `input:invalid:not(:placeholder-shown)`.
11. **Marquee партнерів:** `animation:scrollX 30s linear infinite`, дубль контенту ×2, `:hover→play-state:paused`, краї `mask-image`.
12. **Sticky-CTA bar:** поява після ~600px скролу (`animation-timeline:scroll()`), закриття через прихований checkbox (`#cta-close:checked ~ .cta-bar{transform:translateY(110%)}`).
13. **Floating FAB (є):** `.pulse` лишити; tooltip при hover через `::before content:attr(...)` (опц.).
14. **Magnetic/underline-reveal** на ключових лінках — опційно, легко, не обов'язково.

Глобально: усі трансформи/анімації обгорнути `@media (prefers-reduced-motion:reduce){…transition:none;animation:none;transform:none}` (вже частково є для `.reveal` і `scroll-behavior` — розширити на нові компоненти).

---

## 6. ПОРЯДОК ВПРОВАДЖЕННЯ (для реалізатора)
1. Оновити токени в `:root` (§1) — лишаючи legacy-імена, щоб нічого не зламати.
2. Переписати базові компоненти під нові тіні/радіуси/типографіку (кнопки, картки, hero, header, footer, форма, calc — тільки CSS).
3. Додати фото-утиліти `.media/.op-*/.deskew-*` і оверлеї (§2).
4. Додати нові секції/класи поетапно по сторінках (§3) — спершу `index.html`, потім решта.
5. Нові інтерактиви — CSS-first; JS лише доповнювати новими слухачами.
6. Перевірити, що працюють: мобільне меню, reveal, лічильники, акордеон, лайтбокс, форма (`.form-success`), калькулятор (усі `#r-*`), рік у футері.

## 7. ЧОГО НЕ РОБИТИ
- Не вигадувати цифри (ціни, %, кВт, кількість установок, роки гарантії інвертора) — лишати плейсхолдери з коментарем «замінити на реальні».
- Не перейменовувати/видаляти класи й id з §0.
- Не міняти шляхи/імена файлів у `assets/img` та `assets/video`.
- Не ламати скелет `<header>`/`<footer>`/calc-розмітки — тільки оформлення та точкові доповнення.
