# BUILD SPEC — сайт «ГЕЛІОС ТЕХ» (сонячні електростанції, Полтава)

Статичний багатосторінковий сайт. Чистий HTML/CSS/JS, без збірки. Усі сторінки в корені
проекту. Мова контенту — **українська**. Стиль — преміальний, чистий, з довірою.

## ЗАГАЛЬНІ ПРАВИЛА (обов'язково)
1. **Шапку, футер, блок плаваючих кнопок, `<head>`-підключення шрифтів/CSS і фінальний `<script>`
   копіюйте ВЕРБАТИМ з `index.html`.** Нічого не вигадуйте.
2. У шапці постав `aria-current="page"` на посилання поточної сторінки (і прибери з «Головна»).
3. Використовуйте ТІЛЬКИ наявні класи з `assets/css/styles.css` (див. перелік нижче). Нові компоненти не вигадуйте.
4. Внутрішні сторінки починаються з `.page-hero` (замість `.hero`). Структура:
   ```
   <section class="page-hero">
     <div class="page-hero__bg"><picture>…<img …></picture></div>
     <div class="container">
       <nav class="crumbs"><a href="index.html">Головна</a> / <span>НАЗВА</span></nav>
       <h1>…</h1><p>…</p>
     </div>
   </section>
   ```
5. Блокам додавайте клас `reveal` (і `data-delay="1|2|3"` для каскаду) — це вмикає анімацію появи.
6. Для клікабельних фото-плиток: `<div class="gallery__item" data-lightbox="ШЛЯХ_ДО_JPG">…`.
7. **Чесність контенту:** НЕ вигадуйте конкретні цифри (роки на ринку, к-сть об'єктів) і реальні
   імена клієнтів. Де потрібні такі дані — лишайте нейтральне формулювання або плейсхолдер
   із HTML-коментарем `<!-- замінити на реальні дані -->`.
8. Кожна сторінка закінчується тим самим футером і `<script src="assets/js/main.js" defer></script>`.

## БРЕНД І КОНТАКТИ
- Назва: **ГЕЛІОС ТЕХ** · підпис: «Сонячні електростанції» · слоган: «професійний монтаж за 1–3 дні».
- Регіон: **Полтава та Полтавська область**.
- Телефони: `066 510 20 22` (tel:+380665102022), `099 894 64 65` (tel:+380998946465),
  тех. питання `068 241 92 63` (tel:+380682419263).
- Месенджери: Viber `viber://chat?number=%2B380665102022`, Telegram `https://t.me/+380665102022`,
  WhatsApp `https://wa.me/380665102022`.
- Обладнання: гібридні/мережеві інвертори **Deye**, літієві АКБ **Deye SE-G5.1 Pro-B**, панелі топ-виробників.
- Послуги (з візитки): сонячні електростанції (головне), системи резервного живлення, відеонагляд,
  кондиціонери, освітлення промислових і приватних приміщень. Фішка: «безкоштовне вимірювання потужності».

## CSS-КОМПОНЕНТИ (доступні класи)
`container, section, section--soft, section--dark, section__head (+.left), eyebrow, lead`
`btn (+--primary/--ghost/--dark/--outline-light/--lg/--block)`
`page-hero, page-hero__bg, crumbs`
`grid (+--2/--3/--4), feature (feature__icon,h3,p), service (service__media,service__tag,service__body,service__link)`
`mini-grid, mini · stats, stat, stat__num, stat__label (з data-count/data-suffix для анімації)`
`steps (+--row), step (step__n,h3,p) · gallery, gallery__item (+--tall), gallery__cap`
`split (+--rev), split__media, chip-list · video-wrap · quote (stars,quote__mark,quote__author,quote__avatar)`
`acc, acc__item, acc__q, acc__a · cta-band (cta-band__btns) · form, field, form-note, form-card, form-success`
`calc-grid, calc-card, calc-options, calc-opt, calc-result, calc-row, calc-disclaimer`
`reveal, text-center, mt-s/mt-m/mt-l, note-edit, badge, trust-row`

Іконки — інлайн SVG (24x24, `fill="none" stroke="currentColor" stroke-width="2"`). Беріть приклади з index.html.

## МАНІФЕСТ ЗОБРАЖЕНЬ  (assets/img/)
Для кожного slug є: `-480.webp`, `-768.webp` і JPEG-фолбек (`-1200.jpg`, крім зазначених).
Для великих фото використовуйте `<picture>` з webp 480/768 + `<img src="…-768.webp">` (або jpg-фолбек).
Маленькі прев'ю в сітці — одразу `…-480.webp` чи `…-768.webp`.

ДАХИ (портфоліо): `roof-golden-hour` (jpg 1200), `roof-beige-bluesky` (jpg 1200),
`roof-pink-house` (jpg 960!), `roof-pink-house-2` (jpg 1200), `hero-roof-black-bluesky` (landscape; webp до 1280, jpg 1280).
НАЗЕМНІ: `ground-mount-garden`, `ground-mount-yard`.
КОМАНДА/МОНТАЖ: `team-ground-mount`, `team-installer-roof`, `team-installer-drill`, `team-master-inverter`.
ОБЛАДНАННЯ: `eq-inverter-deye`, `eq-inverter-install`, `eq-deye-batteries`, `eq-deye-screen`,
`eq-distribution-box`, `eq-install-veranda`, `eq-install-wall`.
ВІДЕО: `assets/video/object-montazh.mp4` (постер — `assets/img/hero-roof-black-bluesky-768.webp`).
УВАГА: `roof-pink-house` jpg = `-960.jpg` (не 1200). Інші портретні — `-1200.jpg`.

## РОЗМІТКА КАЛЬКУЛЯТОРА (для kalkulyator.html — вставити ВЕРБАТИМ у `.calc-grid`)
```html
<div class="calc-grid">
  <form id="calc" class="calc-card">
    <div class="field">
      <label for="consumption">Середнє споживання: <b id="cons-val">300 кВт·год/міс</b></label>
      <input id="consumption" name="consumption" type="range" min="50" max="1500" step="25" value="300">
    </div>
    <div class="field"><label>Головна мета</label>
      <div class="calc-options">
        <label class="calc-opt"><input type="radio" name="goal" value="autonomy" checked> Автономність</label>
        <label class="calc-opt"><input type="radio" name="goal" value="economy"> Економія</label>
      </div>
    </div>
    <div class="field"><label>Акумулятори (резерв на ніч і негоду)</label>
      <div class="calc-options">
        <label class="calc-opt"><input type="radio" name="battery" value="yes" checked> Так, потрібні</label>
        <label class="calc-opt"><input type="radio" name="battery" value="no"> Без АКБ</label>
      </div>
    </div>
    <button type="submit" class="btn btn--primary btn--block btn--lg mt-s">Розрахувати станцію</button>
  </form>
  <div id="calc-result" class="calc-result" hidden>
    <h3>Орієнтовний підбір</h3>
    <div class="calc-row"><span>Потужність станції</span><b id="r-power">—</b></div>
    <div class="calc-row"><span>Сонячні панелі</span><b id="r-panels">—</b></div>
    <div class="calc-row"><span>Інвертор</span><b id="r-inverter">—</b></div>
    <div class="calc-row" id="r-battery-row"><span>Акумулятори</span><b id="r-battery">—</b></div>
    <p class="calc-disclaimer">Розрахунок орієнтовний. Точну конфігурацію та кошторис підготуємо
      після безкоштовного вимірювання потужності на об'єкті.</p>
    <a href="kontakty.html" class="btn btn--primary btn--block btn--lg mt-s">Отримати точний розрахунок</a>
  </div>
</div>
```
На kalkulyator.html перед `</body>` додати ОБИДВА скрипти:
`<script src="assets/js/main.js" defer></script>` і `<script src="assets/js/calculator.js" defer></script>`.

## БРИФИ СТОРІНОК
### poslugy.html — «Послуги»
page-hero (фон `eq-inverter-install` або `roof-beige-bluesky`). Далі:
- 3 розгорнуті рішення як `.split` (чергувати `--rev`), кожне з `chip-list` переваг і «кому підходить»:
  Гібридні СЕС (фото eq-install-wall), Мережеві СЕС (roof-beige-bluesky), Станції з АКБ (eq-deye-batteries).
- Сервіс і обслуговування — `feature` або короткий split (eq-inverter-deye).
- «Інші послуги» — `grid--4` з `feature`: Резервне живлення, Відеонагляд, Кондиціонери, Освітлення.
- `cta-band` із кнопками (калькулятор + телефон).

### yak-pratsyuyemo.html — «Як ми працюємо»
page-hero (team-ground-mount). Далі:
- 5 кроків як `steps` (не --row, великі картки з текстом): Заявка → Безкоштовний виїзд і вимірювання →
  Індивідуальний проєкт і кошторис → Монтаж 1–3 дні → Запуск і гарантія.
- `.split` «Безкоштовне вимірювання потужності» (team-master-inverter) з chip-list.
- `.split--rev` «Якість монтажу» (eq-distribution-box) — акуратна проводка, захист, сертифіковане обладнання.
- Блок гарантії (feature або cta).
- `cta-band`.

### roboty.html — «Наші роботи»
page-hero (roof-golden-hour або hero-roof-black-bluesky). Далі:
- Галерея `gallery` з lightbox по всіх дахах і наземних станціях (roof-*, ground-mount-*, hero-roof-*).
- Розділ «Обладнання в домі» — `gallery` (eq-install-veranda, eq-install-wall, eq-inverter-install, eq-deye-screen, eq-deye-batteries, eq-distribution-box).
- Розділ «Команда за роботою» — gallery (team-*).
- Відео-блок (`video-wrap`) з object-montazh.mp4.
- `cta-band`.

### kalkulyator.html — «Калькулятор»
page-hero короткий. Вставити блок калькулятора (розмітка вище). Нижче — короткий текст «як це працює»
(3 кроки/feature) і `cta-band`. Підключити main.js + calculator.js.

### pro-nas.html — «Про нас»
page-hero (team-installer-roof). Далі:
- `.split` хто ми: місцева команда з Полтави, монтаж під ключ, сонячні станції + інші послуги з візитки.
  БЕЗ вигаданих цифр/років. (фото team-installer-drill або team-master-inverter)
- Цінності — `grid--3` `feature`: індивідуальний підхід, сертифіковане обладнання Deye, гарантія/супровід.
- «Команда за роботою» — gallery з team-* фото.
- `cta-band`.

### kontakty.html — «Контакти»
page-hero короткий. Далі `.split`:
- Ліворуч: контакти (3 телефони як посилання tel:, месенджери-кнопки як у футері, регіон Полтава та область,
  «безкоштовне вимірювання потужності»).
- Праворуч: `form-card` із формою `data-lead` (поля name/phone/note як на index.html, кнопка, form-note, form-success).
- Нижче: карта OpenStreetMap Полтави через `<iframe>` (без API-ключа), напр.:
  `<iframe src="https://www.openstreetmap.org/export/embed.html?bbox=34.5%2C49.55%2C34.62%2C49.62&layer=mapnik" style="width:100%;height:380px;border:0;border-radius:18px" loading="lazy"></iframe>`
- `cta-band`.

ТОН копірайтингу: впевнений, людяний, без «впарювання». Короткі сильні заголовки. Вигоди, а не характеристики.
