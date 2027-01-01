// Велоток · Пять исследований каталога на 31.12.2026
// node research-2027-01-01.mjs [путь к папке с исходными JSON] > results.json
// Исходная версия: https://github.com/GBBQ/welotok-ebike-database/tree/39d2dc947d70772b34135e7f277a000faae3c2e9
// Масса и батарея — https://welotok.ru/dannye/massa-i-semnaya-batareya/
// Запас хода — https://welotok.ru/dannye/probeg-1800-vt-ch/
// Штатная зарядка — https://welotok.ru/dannye/vremya-shtatnoy-zaryadki/
// Коды ошибок — https://welotok.ru/dannye/sovpadeniya-kodov-oshibok/
// Колодки Shimano — https://welotok.ru/dannye/kolodki-shimano/
// Данные каталога и расчётные сценарии. Дорожных и стендовых испытаний не проводили.
import { readFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import assert from 'node:assert/strict'

function research(bikes,diagnostics,fitment){
  const split = (rows, key) => {
    const result = Object.create(null)
    for (const row of rows) (result[key(row)] ??= []).push(row)
    return result
  }
  const unique = arr => [...new Set(arr)]
  const distribution = (rows, key) => Object.fromEntries(Object.entries(split(rows, key)).map(([k, v]) => [k, v.length]))
  const known = bikes.filter(b => b.mass_kg > 0)
  const mass = [25,30,35,40].map(limit => {
    const eligible = known.filter(b => b.mass_kg <= limit)
    const confirmed = eligible.filter(b => b.removable === true).sort((a,b) => a.mass_kg - b.mass_kg)
    return {limit, weightOnly: eligible.length, count: confirmed.length, ids: confirmed.map(b => b.id)}
  })
  const pack = bikes.filter(b => b.voltage_v === 60 && b.capacity_ah === 30 && b.energy_wh === 1800)
  const claims = split(pack, b => b.range_claim)
  const range = Object.entries(claims).map(([text, rows]) => ({text, n: rows.length, ids: rows.map(b => b.id)}))
  const route = [18,25,30].map(whPerKm => ({whPerKm, kmWith20PercentReserve: 1800 * 0.8 / whPerKm}))
  const charge = []
  for (const b of bikes) {
    const m = /(?:^|·\s*)(\d+(?:[.,]\d+)?)\s*А$/u.exec(b.charger.trim())
    if (!m || !(b.capacity_ah > 0)) continue
    const amps = Number(m[1].replace(',', '.'))
    if (amps > 0) charge.push({id:b.id, amps, ah:b.capacity_ah, hours:b.capacity_ah / amps})
  }
  charge.sort((a,b) => a.hours - b.hours)
  const n = charge.length
  const medianMinutes = n ? Math.round(30 * (charge[Math.floor((n-1)/2)].hours + charge[Math.floor(n/2)].hours)) : null
  const timeBands = distribution(charge, d => d.hours < 6 ? '<6' : d.hours === 6 ? '=6' : d.hours <= 8 ? '(6,8]' : '>8')
  const collisions = key => {
    const groups = Object.entries(split(diagnostics,key)).filter(([,rows]) => unique(rows.map(d => d.system_id)).length > 1)
    return {keys:groups.length, affected:groups.reduce((s,[,rows]) => s + rows.length,0), matches:groups.map(([k,rows]) => [k,rows.map(r => [r.system_id,r.code])])}
  }
  const exact = collisions(d => d.code)
  const simplified = collisions(d => String(Number(d.code.replace(/^E/,''))))
  const pairs = fitment.filter(d => d.manufacturer === 'Shimano' && d.scope === 'caliper_only')
  const calipers = Object.values(split(pairs, d => d.caliper))
  const pads = distribution(calipers, rows => unique(rows.map(d => d.pad)).length)
  const both = calipers.filter(rows => ['metal','resin'].every(m => rows.some(d => d.material === m))).length
  return {variants:bikes.length, massKnown:known.length, mass, range, route, charge, medianMinutes, timeBands,
    codes:diagnostics.length, exact, simplified, pairs:unique(pairs.map(d => d.caliper+'|'+d.pad)).length,
    calipers:calipers.length, partNumbers:unique(pairs.map(d => d.pad)).length, pads, both}
}

const root = process.argv[2] ?? dirname(fileURLToPath(import.meta.url))
const load = name => JSON.parse(readFileSync(join(root, name+'.json'), 'utf8').replace(/^\uFEFF/, ''))
const results = research(load('bikes'), load('diagnostics'), load('fitment'))
// Контрольные значения относятся к опубликованному срезу.
// При обновлении основной ветки можно передать путь к распакованной версии 39d2dc9.
if (process.argv.includes('--check', 3)) {
  const r = results
  assert.deepEqual([r.variants, r.massKnown, r.charge.length, r.medianMinutes], [46, 39, 31, 400])
  assert.deepEqual(r.mass.map(g=>g.count),[2,7,11,13])
  assert.deepEqual(r.range.map(g=>g.n).sort(), [1,4,5])
  assert.deepEqual([r.codes, r.exact.affected, r.simplified.affected], [84,8,17])
  assert.deepEqual([r.pairs, r.calipers, r.partNumbers, r.both], [240,91,15,60])
  assert.deepEqual(r.pads, {'1':31,'2':15,'3':1,'4':44})
}
console.log(JSON.stringify(results, null, 2))
