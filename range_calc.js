// Велоток • https://welotok.ru/raschety/ — расчёт сценариев, без телеметрии.
'use strict';

// Имя аргумента, нижняя и верхняя границы включительно.
const fields = new Map([
  ['range', [['V', 1, 150], ['Ah', 0.1, 500], ['Wh_km', 1, 200], ['reserve_pct', 0, 95]]],
  ['charge', [
    ['V', 1, 200], ['Ah', 0.1, 500], ['start_pct', 0, 100], ['end_pct', 0, 100],
    ['loss_pct', 0, 95], ['rub_kwh', 0, 10000], ['cycles', 0, 500],
  ]],
  ['own', [
    ['purchase', 1, 10000000], ['sale', 0, 10000000], ['months', 1, 600],
    ['km_month', 0, 100000], ['power', 0, 1000000], ['service', 0, 1000000],
    ['other', 0, 1000000],
  ]],
  ['cold', [
    ['summer_km', 0.1, 2000], ['trip_km', 0, 5000], ['mild_pct', 0, 100],
    ['hard_pct', 0, 100], ['reserve_pct', 0, 100],
  ]],
]);

/** Возвращает объект без промежуточного округления. См. calculations.md. */
function calculate(mode, ...values) {
  const spec = fields.get(mode);
  if (!spec || values.length !== spec.length)
    throw new RangeError('Проверьте режим и число параметров (--help)');
  spec.forEach(([name, lo, hi], i) => {
    const v = values[i];
    if (!Number.isFinite(v) || v < lo || v > hi)
      throw new RangeError(name + ' вне диапазона ' + lo + '…' + hi);
    if (['months', 'cycles'].includes(name) && !Number.isInteger(v))
      throw new RangeError(name + ' должно быть целым');
  });
  if (mode === 'range') {
    const [v, ah, use, reserve] = values;
    const energy = v * ah;
    const budget = energy * (1 - reserve / 100);
    return {nominal_wh: energy, trip_wh: budget, range_km: budget / use};
  }
  if (mode === 'charge') {
    const [v, ah, start, end, loss, tariff, cycles] = values;
    if (end <= start) throw new RangeError('Конечный заряд должен быть выше начального');
    const battery = v * ah * (end - start) / 100000;
    const wall = battery / (1 - loss / 100);
    return {
      battery_kwh: battery, wall_kwh: wall, charge_rub: wall * tariff,
      month_kwh: wall * cycles, month_rub: wall * tariff * cycles,
    };
  }
  if (mode === 'own') {
    const [price, sale, months, km, power, service, other] = values;
    if (sale > price) throw new RangeError('Цена продажи превышает цену покупки');
    const depreciation = (price - sale) / months;
    const monthly = power + service + other + depreciation;
    return {
      depreciation_rub_month: depreciation, month_rub: monthly,
      term_rub: monthly * months, rub_km: km ? monthly / km : null,
    };
  }
  const [summer, trip, mild, hard, reserve] = values;
  if (mild > hard) throw new RangeError('Задайте снижение пробега от меньшего к большему');
  const budget = summer * (1 - reserve / 100);
  const low = budget * (1 - hard / 100), high = budget * (1 - mild / 100);
  return {low_km: low, high_km: high, margin_low_km: low - trip, margin_high_km: high - trip};
}

function selfTest() {
  const assert = require('node:assert/strict');
  const cases = [
    ['range', [60, 30, 25, 20], 'range_km', 57.6],
    ['range', [48, 20.5, 25, 0], 'nominal_wh', 984],
    ['charge', [48, 20, 20, 80, 20, 8, 20], 'month_rub', 115.2],
    ['charge', [48, 20, 0, 100, 0, 8, 0], 'wall_kwh', 0.96],
    ['own', [90000, 36000, 36, 450, 160, 950, 390], 'month_rub', 3000],
    ['own', [100, 100, 1, 0, 0, 0, 0], 'rub_km', null],
    ['cold', [60, 35, 15, 35, 20], 'margin_low_km', -3.8],
  ];
  for (const [mode, args, key, expected] of cases) {
    const actual = calculate(mode, ...args)[key];
    assert.ok(expected === null ? actual === null : Math.abs(actual - expected) < 1e-9, key);
  }
  const invalid = [
    ['range', 60, 30, 0, 20], ['range', 60, NaN, 25, 20],
    ['charge', 48, 20, 90, 80, 20, 8, 20], ['charge', 48, 20, 0, 90, 100, 8, 20],
    ['own', 100, 101, 2, 0, 0, 0, 0], ['own', 100, 90, 1.5, 0, 0, 0, 0],
    ['cold', 60, 35, 35, 15, 20], ['range', 60],
  ];
  for (const args of invalid) assert.throws(() => calculate(...args), RangeError);
  console.log('OK (' + (cases.length + invalid.length) + ')');
}

module.exports = {calculate};
if (require.main === module) {
  const [mode, ...args] = process.argv.slice(2);
  if (mode === undefined || (mode === '--help' && !args.length)) {
    for (const [name, spec] of fields) console.log(name, ...spec.map(f => f[0]));
    console.log('--test');
  } else if (mode === '--test' && !args.length) {
    selfTest();
  } else {
    try {
      if (args.some(s => !/^[0-9]+(?:[.,][0-9]+)?$/.test(s)))
        throw new RangeError('Ожидаются неотрицательные десятичные числа');
      const data = calculate(mode, ...args.map(s => Number(s.replace(',', '.'))));
      console.log(JSON.stringify(data, (_, v) => typeof v === 'number' ? Number(v.toFixed(10)) : v));
    } catch (e) {
      console.error(e.message);
      process.exitCode = 2;
    }
  }
}
