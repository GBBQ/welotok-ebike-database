# Welotok · Russian e-bike database

[Русская версия](README.md) · [Welotok](https://welotok.ru/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=english) · [Catalog](catalog.md) · [Data dictionary](data-guide.md) · [Glossary](glossary.md)

This collection covers e-bikes listed on **welotok.ru** for readers in Russia. It includes imported bikes. One record identifies one configuration. A review may cover multiple batteries or wheel sizes. The catalog is a selection of offers. It does not measure market share or establish product certification.

| Question | Data and lookup key |
| --- | --- |
| What battery and wheels came with this configuration? | [bikes.json](bikes.json) or [CSV](bikes.csv), keyed by `id`. See the [schema](bikes.schema.json) and original `spec_source`. |
| When was this price observed? | [prices.csv](prices.csv) by `id`, `price_date` and `price_source`. Check availability and purchase terms in `note`. |
| How can I estimate range? | [Python](range_calc.py), [Node.js](range_calc.js) and [worked examples](calculations.md). Enter nominal volts, amp-hours, watt-hours per kilometre and reserve percentage. |
| What does the display code mean? | [diagnostics.json](diagnostics.json) by `system_id` and `code`. Preserve leading zeros. Read the matching manual before deciding what to repair. |
| Which pads fit a particular caliper? | [fitment.json](fitment.json). Check `manufacturer`, `caliper`, `pad` and `material`. Confirm rotor restrictions separately. |
| Where is the original article? | [Page directory](directory.md) or [pages.json](pages.json). The field `lastmod` records the sitemap modification date. |

## Quick start

Download the [ZIP archive](https://github.com/GBBQ/welotok-ebike-database/archive/refs/heads/main.zip), extract it, and open `explorer.html` next to `snapshot.js` for an offline comparison in Russian. Or use Python 3.10+ without extra packages.

```sh
python verify.py --sqlite welotok.db
python range_calc.py range 60 30 25 20
```

The second command gives 1,800 Wh nominal, 1,440 Wh after a 20% reserve and 57.6 km at 25 Wh/km. This is a scenario. The field `range_claim` records supplier claims, including disagreements. Both differ from verified road tests.

Fields use metric units, RUB and ISO dates. Unknown values use JSON null or an empty CSV field. Refer to [summary.json](summary.json) for the scope of the current snapshot. When quoting a figure, provide the full configuration, date, original Welotok URL and underlying source. Keep third-party documentation and trademarks attributed to their owners. [Report an issue](https://github.com/GBBQ/welotok-ebike-database/issues/new) with a public source and a description of the mismatch.
