/* ГЕЛІОС ТЕХ — калькулятор сонячної станції (орієнтовний підбір) */
(function () {
  'use strict';
  const form = document.getElementById('calc');
  if (!form) return;

  const out = {
    consVal: document.getElementById('cons-val'),
    power: document.getElementById('r-power'),
    panels: document.getElementById('r-panels'),
    inverter: document.getElementById('r-inverter'),
    battery: document.getElementById('r-battery'),
    batteryRow: document.getElementById('r-battery-row'),
    result: document.getElementById('calc-result'),
  };

  const PANEL_W = 550;                    // потужність однієї панелі, Вт
  const BATT_MODULE = 5.12;               // ємність модуля Deye SE-G5.1, кВт·год
  const INVERTERS = [5, 6, 8, 10, 12, 16];// типорозміри гібридних інверторів Deye, кВт

  function pickInverter(kw) {
    return INVERTERS.find((v) => v >= kw) || INVERTERS[INVERTERS.length - 1];
  }
  function round05(v) { return Math.max(1.5, Math.round(v * 2) / 2); }

  function calc() {
    const monthly = parseFloat(form.consumption.value);   // кВт·год / міс
    const goal = (form.querySelector('input[name="goal"]:checked') || {}).value || 'autonomy';
    const wantBattery = (form.querySelector('input[name="battery"]:checked') || {}).value === 'yes';
    const daily = monthly / 30;

    let pv, battKwh;
    if (goal === 'autonomy') {
      pv = round05(daily / 2.5);            // запас на автономність
      battKwh = Math.max(daily * 0.7, BATT_MODULE);
    } else {
      pv = round05(daily / 3.3);            // економія / зелений тариф
      battKwh = wantBattery ? Math.max(daily * 0.4, BATT_MODULE) : 0;
    }
    const panels = Math.ceil((pv * 1000) / PANEL_W);
    const modules = battKwh > 0 ? Math.ceil(battKwh / BATT_MODULE) : 0;
    const battReal = modules * BATT_MODULE;
    const inv = pickInverter(pv);

    if (out.consVal) out.consVal.textContent = monthly + ' кВт·год/міс';
    if (out.power) out.power.textContent = pv.toFixed(1).replace('.0', '') + ' кВт';
    if (out.panels) out.panels.textContent = panels + ' шт × 550 Вт';
    if (out.inverter) out.inverter.textContent = 'Deye ~' + inv + ' кВт (гібридний)';
    if (out.batteryRow) out.batteryRow.style.display = modules > 0 ? '' : 'none';
    if (out.battery && modules > 0) {
      out.battery.textContent = modules + ' × Deye 5,1 кВт·год = ' + battReal.toFixed(1).replace('.0', '') + ' кВт·год';
    }
    if (out.result) out.result.hidden = false;
  }

  form.addEventListener('input', calc);
  form.addEventListener('submit', (e) => { e.preventDefault(); calc(); out.result.scrollIntoView({ behavior: 'smooth', block: 'center' }); });
  calc(); // початковий розрахунок
})();
